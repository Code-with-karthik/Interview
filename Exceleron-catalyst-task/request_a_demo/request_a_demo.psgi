use strict;
use warnings;

use request_a_demo;

my $app = request_a_demo->apply_default_middlewares(request_a_demo->psgi_app);
$app;

