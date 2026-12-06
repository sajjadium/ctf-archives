#include <fcntl.h>
#include <gnu/libc-version.h>
#include <inttypes.h>
#include <linux/prctl.h>
#include <signal.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdnoreturn.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/prctl.h>
#include <sys/wait.h>
#include <unistd.h>

#ifndef PR_SET_SYSCALL_USER_DISPATCH
#define PR_SET_SYSCALL_USER_DISPATCH 59
#endif
#ifndef PR_SYS_DISPATCH_OFF
#define PR_SYS_DISPATCH_OFF 0
#endif
#ifndef PR_SYS_DISPATCH_ON
#define PR_SYS_DISPATCH_ON 1
#endif
#ifndef SYSCALL_DISPATCH_FILTER_ALLOW
#define SYSCALL_DISPATCH_FILTER_ALLOW 0
#endif
#ifndef SYSCALL_DISPATCH_FILTER_BLOCK
#define SYSCALL_DISPATCH_FILTER_BLOCK 1
#endif

#define PROG_SIZE 0x1000
#define USER_DISPATCH_SWITCH_SIZE 0x1000
#define MESSAGE_SIZE 0x2000

#define MESSAGE_READY 0x1

#define N_REGS 0x100
#define N_LABELS 0x10
#define N_SYS_ARGS 0x2

typedef struct {
  size_t ready;
  size_t size;
  char buf[MESSAGE_SIZE];
} message_t;

typedef enum { IMM = 0, REG = 1, MEM = 2 } operand_type_t;
typedef enum { ABORT = 1, BRK = 45 } sys_nb_t;

#define N_SYS (BRK + 1)

typedef enum {
  ADD = 0,
  SUB = 1,
  MUL = 2,
  MOV = 3,
  SYS = 4,
  XOR = 5,
  LSR = 6,
} opcode_t;

typedef struct {
  operand_type_t type;
  int32_t value;
} operand_t;

typedef struct {
  opcode_t op;
  operand_t a;
  operand_t b;
} ins_t;

typedef struct {
  uint32_t sys_nb;
  operand_t args[N_SYS_ARGS];
  int32_t out;
} sys_args_t;

#define DATA_MIN_SIZE sizeof(sys_args_t)
#define DATA_MAX_SIZE 0x20000

typedef struct {
  char *data;
  int32_t regs[N_REGS];
  size_t data_size;
} state_t;

typedef int (*sys_call_f)(state_t *, sys_args_t *);

int handle_brk(state_t *, sys_args_t *);
int handle_abort(state_t *, sys_args_t *);

const sys_call_f sys_call_defaults[N_SYS] = {[BRK] = handle_brk,
                                             [ABORT] = handle_abort};
sys_call_f sys_call_table[N_SYS];

ins_t prog[PROG_SIZE] = {0};

volatile message_t *message = NULL;

noreturn void die(char *msg, size_t size) {
  if (size > sizeof message->buf) {
    message->size = sizeof message->buf;
  } else {
    message->size = size;
  }
  memcpy((char *)message->buf, msg, message->size);
  message->ready = 1;
  while (1)
    ;
}

extern char __executable_start[];
extern char __etext[];

int cfi(state_t *state, sys_call_f target) {

  // pc not in .text => early cfi fail
  if (((void *)target < (void *)__executable_start ||
       (void *)target >= (void *)__etext)) {
    return 1;
  }

  for (size_t i = 0; i < N_SYS; ++i) {

    if ((void *)sys_call_defaults[i] != NULL &&
        sys_call_defaults[i] == target) {
      return 1;
    }
  }

  return 0;
}

int valid_sys_nb(uint32_t sys_nb) {
  switch (sys_nb) {
  case BRK:
  case ABORT:
    return 1;
  default:
    return 0;
  }
}

#define DIE(msg) die(msg "\n", __builtin_strlen(msg "\n"))

int32_t *get_operand_addr(state_t *state, operand_t *operand) {

  size_t idx = (size_t)operand->value;

  if (operand->type != MEM && operand->type != REG && operand->type != IMM) {
    DIE("invalid operand type");
  }

  if (operand->type == MEM && state->data_size > DATA_MAX_SIZE) {
    DIE("memory corruption");
  }

  if (operand->type == REG && idx < N_REGS) {
    return &state->regs[idx];
  }

  if (operand->type == MEM && state->data &&
      state->data_size >= sizeof(int32_t) &&
      idx <= state->data_size - sizeof(int32_t)) {
    return (int32_t *)&state->data[idx];
  }

  return NULL;
}

int32_t get_operand_value(state_t *state, operand_t *operand) {
  int32_t *addr = NULL;

  if (operand->type == IMM) {
    return operand->value;
  }

  addr = get_operand_addr(state, operand);

  if (!addr) {
    DIE("operand null deref");
  }

  return *addr;
}

int handle_brk(state_t *state, sys_args_t *sys_args) {
  int32_t amount = sys_args->args[0].value;
  size_t data_size = state->data_size + amount;
  size_t tmp_data_size = data_size;
  char *data = NULL;

  if (data_size > DATA_MAX_SIZE) {
    amount -= (data_size - DATA_MAX_SIZE);
    data_size = DATA_MAX_SIZE;
  }

  if (data_size < DATA_MIN_SIZE) {
    state->data = NULL;
    state->data_size = 0;
    return 0;
  }

  if (data_size <= state->data_size) {
    state->data_size = data_size;
    return amount;
  }

  data = malloc(data_size);
  memset(data, 0, data_size);

  if (!data) {
    DIE("malloc failed");
    return 0;
  }

  if (state->data) {
    memcpy(data, state->data, state->data_size);
    free(state->data);
  }

  state->data = data;
  state->data_size = data_size;
  return amount;
}

noreturn int handle_abort(state_t *state, sys_args_t *sys_args) {
  char *msg = NULL;
  size_t size = 0;

  if (sys_args->args[0].type != MEM || sys_args->args[1].type != IMM) {
    DIE("bad abort args");
  }
  msg = (char *)get_operand_addr(state, &sys_args->args[0]);
  size = get_operand_value(state, &sys_args->args[1]);

  die(msg, size);
}

void handle_sys(state_t *state, operand_t *a, operand_t *b) {
  sys_args_t sys_args = {0};
  void *a_addr = NULL;
  sys_call_f f;

  a_addr = get_operand_addr(state, a);

  memcpy(&sys_args, a_addr, sizeof sys_args);

  if (!valid_sys_nb(sys_args.sys_nb)) {
    DIE("unexpected syscall number");
  }

  f = sys_call_table[sys_args.sys_nb];

  if (!cfi(state, f)) {
    DIE("unexpected syscall handler");
  }

  sys_args.out = f(state, &sys_args);
  memcpy(a_addr, &sys_args, sizeof sys_args);
}

void process_ins(state_t *state, ins_t *prog, int32_t pc) {
  int32_t *a = NULL;
  char *brk = NULL;
  int16_t brk_amount = 0;
  ins_t *ins = NULL;

  ins = &prog[pc];

  a = get_operand_addr(state, &ins->a);

  if (!a) {
    DIE("null deref");
  }

  switch (ins->op) {
  case ADD:
    *a += get_operand_value(state, &ins->b);
    break;
  case SUB:
    *a -= get_operand_value(state, &ins->b);
    break;
  case MUL:
    *a *= get_operand_value(state, &ins->b);
    break;
  case MOV:
    *a = get_operand_value(state, &ins->b);
    break;
  case XOR:
    *a ^= get_operand_value(state, &ins->b);
    break;
  case LSR:
    *a >>= get_operand_value(state, &ins->b);
    break;
  case SYS:
    handle_sys(state, &ins->a, &ins->b);
    break;
  default:
    DIE("invalid opcode");
    break;
  }
}

void disable_syscalls() {
  uint8_t *user_dispatch_switch = NULL;

  user_dispatch_switch =
      mmap(NULL, USER_DISPATCH_SWITCH_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);

  if (user_dispatch_switch == MAP_FAILED) {
    perror("mmap");
    exit(EXIT_FAILURE);
  }

  *user_dispatch_switch = SYSCALL_DISPATCH_FILTER_BLOCK;

  if (mprotect(user_dispatch_switch, USER_DISPATCH_SWITCH_SIZE, PROT_READ)) {
    perror("mprotect");
    exit(EXIT_FAILURE);
  }

  if (prctl(PR_SET_SYSCALL_USER_DISPATCH, PR_SYS_DISPATCH_ON, 0, 0,
            user_dispatch_switch)) {
    perror("prctl");
    exit(EXIT_FAILURE);
  }
}

void sig_child_handler(int sig) {
  if (waitpid(-1, NULL, WNOHANG) < 0) {
    perror("waitpid");
    puts("child exited unexpectedly :c");
    exit(1);
  }
}

int wait_data(pid_t pid) {

  while (!message->ready)
    ;

  kill(pid, SIGKILL);

  if (waitpid(pid, NULL, 0) < 0) {
    perror("waitpid");
    return EXIT_FAILURE;
  }

  message->ready = 0;
  if (message->size > MESSAGE_SIZE) {
    message->size = MESSAGE_SIZE;
  }

  if (write(STDOUT_FILENO, (char *)message->buf, message->size) < 0) {
    perror("write");
    return EXIT_FAILURE;
  }

  return EXIT_SUCCESS;
}

void process_prog() {
  state_t *state = NULL;
  sys_args_t sys_args;

  memcpy(sys_call_table, sys_call_defaults, sizeof sys_call_table);

  state = calloc(1, sizeof *state);

  if (!state) {
    DIE("calloc failed");
  }

  sys_args.sys_nb = BRK;
  sys_args.args[0].type = IMM;
  sys_args.args[0].value = DATA_MIN_SIZE;
  if (handle_brk(state, &sys_args) != DATA_MIN_SIZE) {
    DIE("init data fail!");
  }

  for (size_t pc = 0; pc < 0x100; ++pc) {
    process_ins(state, prog, pc);
  }
}

int main(int argc, char **argv) {
  pid_t pid = -1;

  setbuf(stdin, NULL);
  setbuf(stdout, NULL);
  setbuf(stderr, NULL);

  printf("glibc %s (%s)\n", gnu_get_libc_version(), gnu_get_libc_release());

  message = mmap(NULL, sizeof *message, PROT_READ | PROT_WRITE,
                 MAP_SHARED | MAP_ANONYMOUS, -1, 0);

  if (message == MAP_FAILED) {
    perror("mmap");
    return EXIT_FAILURE;
  }

  pid = fork();

  if (pid < 0) {
    perror("fork");
    return EXIT_FAILURE;
  }

  if (pid) {
    return wait_data(pid);
  }

  printf("prog> ");

  read(STDIN_FILENO, prog, sizeof prog);

  disable_syscalls();

  process_prog();

  return EXIT_SUCCESS;
}
