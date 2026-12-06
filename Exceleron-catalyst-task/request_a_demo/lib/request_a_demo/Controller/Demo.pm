package request_a_demo::Controller::Demo;
use Moose;
use namespace::autoclean;
use Email::Sender::Simple qw(sendmail);
use Email::Sender::Transport::SMTPS ();
use Email::Simple ();
use Email::Simple::Creator ();

BEGIN { extends 'Catalyst::Controller'; }

=head1 NAME

request_a_demo::Controller::Demo - Catalyst Controller

=head1 DESCRIPTION

Catalyst Controller.

=head1 METHODS

=cut


=head2 index

=cut

sub index :Path :Args(0) {
    my ( $self, $c ) = @_;

    $c->response->body('Matched request_a_demo::Controller::Demo in Demo.');
}


sub demo_page : Local {
	my ($self, $c) = @_;
	$c->stash->{template} = 'demo/demo_page.tt';
}

sub send_mail : Local {

	my ($self, $c)  = @_;

	my $firstname   = $c->request->param( 'fname' );
	my $lastname   = $c->request->param( 'lname' );
	my $companyname = $c->request->param( 'cname' );
	my $email       = $c->request->param( 'email' );
	my $phone       = $c->request->param( 'phone' );
	
	my $smtpserver  = 'smtp.domain.com.';
	my $smtpport     = 587;
	my $smtpuser     = 'yourusername@domain.com';
	my $smtppassword = 'youpassword'; ## Plug in your password here
	my $body_content = "Dear Exceleron Admin.\n\n\tSomeone requested demo for MyUsage.com Prepay program, here are the details.\n\n\tFirst Name  : $firstname\n\tLast Name   : $lastname\n\tCompany     : $companyname\n\tEmail          : $email\n\nThanks,\nVia Exceleron Website\n";
	my $transport = Email::Sender::Transport::SMTPS->new({
  	   host => $smtpserver,
           port => $smtpport,
           ssl => "starttls",
           sasl_username => $smtpuser,
           sasl_password => $smtppassword,
	});

	my $email = Email::Simple->create(
	  header => [
          		To      => 'exceloranadmin@domain.com',
          		From    => 'fromusername@doamin.com',
          		Subject => 'Request for Demo',
                   ],
  	body => $body_content,
);

	sendmail($email, { transport => $transport });

	
	$c->stash->{template} = 'demo/demo_msg.tt';
}
=encoding utf8

=head1 AUTHOR

Karthikeyan

=head1 LICENSE

This library is free software. You can redistribute it and/or modify
it under the same terms as Perl itself.

=cut

__PACKAGE__->meta->make_immutable;

1;
