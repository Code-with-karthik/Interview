use strict;
use warnings;
use Test::More;


use Catalyst::Test 'request_a_demo';
use request_a_demo::Controller::Demo;

ok( request('/demo')->is_success, 'Request should succeed' );
done_testing();
