declare const CSRF_TOKEN: string;
declare const SENDING_MESSAGE: string;
declare const MESSAGE_VALID: string;
declare const MESSAGE_INVALID: string;
declare const REQUEST_CONTACT_URL: string;
declare const REQUEST_CONTACT_INFO_URL: string;


$(function() {
    $("#button-contact").on("click", onButtonContactClick);
    $("#msg_id_captcha_1, #phone-input, #email-input").on("keyup", (e) => {
        if (e.which === 13) {
            onButtonContactClick();
        }
    });

    $('#button-show-contact').on("click", onButtonShowContactClick);
    $("#info_id_captcha_1").on("keyup", (e) => {
        if (e.which === 13) {
            onButtonShowContactClick();
        }
    });
});

const onButtonShowContactClick = () => {
    var captcha_0 = $("#info_id_captcha_0").val() as string;
    var captcha_1 = $("#info_id_captcha_1").val() as string;

    if (captcha_1.length === 0) {
        $("#info_id_captcha_1").addClass("is-invalid");
        return;
    } else {
        $("#info_id_captcha_1").removeClass("is-invalid");
    }

    callRequestContactInfo(CSRF_TOKEN, captcha_0, captcha_1);
};


const onButtonContactClick = () => {
    const emailRegex = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}$/;
    var email = $("#email-input").val() as string;
    var message = $("#message-input").val() as string;
    var phone = $("#phone-input").val() as string;
    var captcha_0 = $("#msg_id_captcha_0").val() as string;
    var captcha_1 = $("#msg_id_captcha_1").val() as string;

    if (captcha_1.length === 0) {
        $("#msg_id_captcha_1").addClass("is-invalid");
        return;
    } else {
        $("#msg_id_captcha_1").removeClass("is-invalid");
    }

    if (email.length === 0 || !emailRegex.test(email)) {
        $("#email-input").addClass("is-invalid");
        return;
    } else {
        $("#email-input").removeClass("is-invalid");
    }

    if (message.length === 0) {
        $("#message-input").addClass("is-invalid");
        return;
    } else {
        $("#message-input").removeClass("is-invalid");
    }


    $("#input-form").hide();
    $("#input-response").text(SENDING_MESSAGE);
    $("#input-response").show();

    
    callRequestContact(CSRF_TOKEN, email, message, phone, captcha_0, captcha_1);
};

const callRequestContact = (csrf_token: string, email: string, message: string, phone: string, captcha_0: string, captcha_1: string) => {
    $.ajax({
        type: "POST",
        url: REQUEST_CONTACT_URL,
        data: {
            'csrfmiddlewaretoken': csrf_token,
            'your_mail': email,
            'your_message': message,
            'your_phone': phone,
            'captcha_0': captcha_0,
            'captcha_1': captcha_1,
        },
        success: (r) => {
            if (r.success) {
                $("#input-response").text(MESSAGE_VALID);
            } else {
                if (r.response && r.response.captcha) {
                    msgCaptchaFailed();
                } else {
                    $("#input-response").text(MESSAGE_INVALID);
                }
            }
        },
        error: () => {
            $("#input-response").text(MESSAGE_INVALID);
            $("#input-response").show();
        }
    })
};

const msgCaptchaFailed = () => {
    refreshCaptcha(".msg_captcha", "#msg_id_captcha_0", "#msg_id_captcha_1");
    $("#input-form").show();
    $("#msg_id_captcha_1").addClass("is-invalid");
    $("#input-response").hide();
};

const infoCaptchaFailed = () => {
    refreshCaptcha(".info_captcha", "#info_id_captcha_0", "#info_id_captcha_1");
    $("#info_id_captcha_1").addClass("is-invalid");
};

const refreshCaptcha = (imageClass: string, idCaptcha0: string, idCaptcha1: string) => {
    $.getJSON("/captcha/refresh/", function (result) {
        $(imageClass).attr('src', result['image_url']);
        $(idCaptcha0).val(result['key'])
        $(idCaptcha1).val("")
    });
};

const callRequestContactInfo = (csrf_token: string, captcha_0: string, captcha_1: string) => {
    $.ajax({
        type: "GET",
        url: REQUEST_CONTACT_INFO_URL,
        data: {
            'csrfmiddlewaretoken': csrf_token,
            'captcha_0': captcha_0,
            'captcha_1': captcha_1,
        },
        success: (r) => {
            if (r.success) {
                $('#output-number')
                    .removeClass("blur")
                    .removeClass("unselectable");
        
                $('#output-mail')
                    .removeClass("blur")
                    .removeClass("unselectable");
                
                $('#output-number').text(r.response.number);
                $('#output-mail').text(r.response.email);
            } else {
                if (r.response && r.response.captcha) {
                    infoCaptchaFailed();
                }
            }
        },
        error: () => {
            
        }
    })
};