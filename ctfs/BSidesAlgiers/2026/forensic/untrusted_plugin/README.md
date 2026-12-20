forensics disk docker linux
A customer site rollout on sites-node-07 left a maintenance job that matches no approved change ticket. The dashboard kept its completion state, but not the site it ran for.
The provider runs customer PHP sites in containers, customers manage their own plugins, and some maintenance jobs load a site's enabled plugins.
All that was preserved is a raw ext4 image of the node's /var. Find the request and the site, and establish where that PHP code actually ran.

Start with IR-BRIEF.md.
Flag format: shellmates{<action>_<request-uuid>_<site-uuid>_<execution-uuid>}

The Sleuth Kit, journalctl, jq, gzip and coreutils are enough.

Author: tarek-ait
