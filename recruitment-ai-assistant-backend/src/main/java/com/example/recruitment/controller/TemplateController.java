package com.example.recruitment.controller;

import org.springframework.core.io.ClassPathResource;
import org.springframework.core.io.Resource;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.io.IOException;
import java.io.InputStream;

@RestController
@RequestMapping("/templates")
public class TemplateController {

    @GetMapping("/resume-template.docx")
    public ResponseEntity<byte[]> downloadResumeTemplate() {
        try {
            // 尝试从classpath加载模板文件
            Resource resource = new ClassPathResource("templates/resume-template.docx");
            
            if (!resource.exists()) {
                // 如果文件不存在，创建一个简单的响应
                String message = "简历模板文件不存在，请联系管理员";
                return ResponseEntity.status(404)
                        .contentType(MediaType.TEXT_PLAIN)
                        .body(message.getBytes());
            }
            
            // 读取文件内容
            InputStream inputStream = resource.getInputStream();
            byte[] content = inputStream.readAllBytes();
            inputStream.close();
            
            // 设置响应头
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_OCTET_STREAM);
            headers.setContentDispositionFormData("attachment", "resume-template.docx");
            headers.setContentLength(content.length);
            
            return ResponseEntity.ok()
                    .headers(headers)
                    .body(content);
        } catch (IOException e) {
            // 处理异常
            String errorMessage = "下载模板失败：" + e.getMessage();
            return ResponseEntity.status(500)
                    .contentType(MediaType.TEXT_PLAIN)
                    .body(errorMessage.getBytes());
        }
    }
}
