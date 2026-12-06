#!/usr/bin/env perl
use strict;
use warnings;
use Test::More;

use Catalyst::Test 'request_a_demo';

ok( request('/')->is_success, 'Request should succeed' );

done_testing();
