#!/usr/bin/env perl

use Catalyst::ScriptRunner;
Catalyst::ScriptRunner->run('request_a_demo', 'Test');

1;

=head1 NAME

request_a_demo_test.pl - Catalyst Test

=head1 SYNOPSIS

request_a_demo_test.pl [options] uri

 Options:
   --help    display this help and exits

 Examples:
   request_a_demo_test.pl http://localhost/some_action
   request_a_demo_test.pl /some_action

 See also:
   perldoc Catalyst::Manual
   perldoc Catalyst::Manual::Intro

=head1 DESCRIPTION

Run a Catalyst action from the command line.

=head1 AUTHORS

Catalyst Contributors, see Catalyst.pm

=head1 COPYRIGHT

This library is free software. You can redistribute it and/or modify
it under the same terms as Perl itself.

=cut
