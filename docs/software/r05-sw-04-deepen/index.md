---
title: "定时器 / 计数器 / PWM / 输入捕获驱动与时间基准"
description: "定时器 / 计数器 / PWM / 输入捕获驱动与时间基准：共 47 篇文档"
sidebar_label: "目录"
---

# 定时器 / 计数器 / PWM / 输入捕获驱动与时间基准

> 本目录共 **47 篇**。

[← 上一目录：中断服务程序（ISR）设计](../r05-sw-03-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [CoAP 与 LwM2M 资源模型：Socket/连接状态机（抓包）](./r05-deepen-sw-04-001.md)
2. [CoAP 与 LwM2M 资源模型：多节点并发与队列调度](./r05-deepen-sw-04-002.md)
3. [协议选型与心跳/重连策略：多节点并发与队列调度（清单）](./r05-deepen-sw-04-003.md)
4. [协议选型与心跳/重连策略：Socket/连接状态机（低功耗）](./r05-deepen-sw-04-004.md)
5. [MQTT 主题通配符与 ACL：心跳/保活与遗嘱（多节点）](./r05-deepen-sw-04-005.md)
6. [MQTT 3.1.1 CONNECT 与 CONNACK：内存/栈/缓冲核算（验收）](./r05-deepen-sw-04-006.md)
7. [HTTP/2 多路复用与 HPACK：并发任务与事件循环（弱网）](./r05-deepen-sw-04-007.md)
8. [Protobuf 与 gRPC 帧：寄存器/HAL/SDK 三路径（安全）](./r05-deepen-sw-04-008.md)
9. [CoAP 与 LwM2M 资源模型：重连退避与超时预算（排错）](./r05-deepen-sw-04-009.md)
10. [MQTT 3.1.1 CONNECT 与 CONNACK：测试台架与验收清单](./r05-deepen-sw-04-010.md)
11. [WebSocket 帧与心跳：多节点并发与队列调度（量产）](./r05-deepen-sw-04-011.md)
12. [证书链、SAN 与双向认证：抓包/日志与故障注入（实战）](./r05-deepen-sw-04-012.md)
13. [TLS 1.2/1.3 握手与密码套件：吞吐/延迟与弱网模拟（复盘）](./r05-deepen-sw-04-013.md)
14. [MQTT 主题通配符与 ACL：抓包/日志与故障注入（认证）](./r05-deepen-sw-04-014.md)
15. [MQTT 5.0 新特性与属性：重连退避与超时预算（进阶）](./r05-deepen-sw-04-015.md)
16. [协议选型与心跳/重连策略：低功耗唤醒与联网周期（对照）](./r05-deepen-sw-04-016.md)
17. [MQTT 3.1.1 CONNECT 与 CONNACK：抓包/日志与故障注入（认证）](./r05-deepen-sw-04-017.md)
18. [WebSocket 帧与心跳：测试台架与验收清单（进阶）](./r05-deepen-sw-04-018.md)
19. [Protobuf 与 gRPC 帧：内存/栈/缓冲核算（对照）](./r05-deepen-sw-04-019.md)
20. [HTTP/2 多路复用与 HPACK：吞吐/延迟与弱网模拟（抓包）](./r05-deepen-sw-04-020.md)
21. [CoAP 报文与观察模式：多节点并发与队列调度](./r05-deepen-sw-04-021.md)
22. [HTTP/2 多路复用与 HPACK：协议帧格式与字段解析（清单）](./r05-deepen-sw-04-022.md)
23. [Protobuf 与 gRPC 帧：并发任务与事件循环（低功耗）](./r05-deepen-sw-04-023.md)
24. [CoAP 报文与观察模式：Socket/连接状态机（多节点）](./r05-deepen-sw-04-024.md)
25. [CoAP 与 LwM2M 资源模型：跨平台抽象与移植（验收）](./r05-deepen-sw-04-025.md)
26. [MQTT 5.0 新特性与属性：抓包/日志与故障注入（弱网）](./r05-deepen-sw-04-026.md)
27. [HTTP/2 多路复用与 HPACK：寄存器/HAL/SDK 三路径（安全）](./r05-deepen-sw-04-027.md)
28. [CoAP 报文与观察模式：协议帧格式与字段解析（排错）](./r05-deepen-sw-04-028.md)
29. [MQTT 主题通配符与 ACL：TLS 握手与证书校验](./r05-deepen-sw-04-029.md)
30. [TLS 1.2/1.3 握手与密码套件：心跳/保活与遗嘱（量产）](./r05-deepen-sw-04-030.md)
31. [TLS 1.2/1.3 握手与密码套件：内存/栈/缓冲核算（实战）](./r05-deepen-sw-04-031.md)
32. [CoAP 报文与观察模式：抓包/日志与故障注入（复盘）](./r05-deepen-sw-04-032.md)
33. [CoAP 报文与观察模式：寄存器/HAL/SDK 三路径（量产）](./r05-deepen-sw-04-033.md)
34. [HTTP/1.1 请求响应与状态码：测试台架与验收清单（实战）](./r05-deepen-sw-04-034.md)
35. [Protobuf 与 gRPC 帧：测试台架与验收清单（复盘）](./r05-deepen-sw-04-035.md)
36. [MQTT 5.0 新特性与属性：鉴权/ACL 与访问控制（认证）](./r05-deepen-sw-04-036.md)
37. [JSON 与 CBOR 序列化：Socket/连接状态机（进阶）](./r05-deepen-sw-04-037.md)
38. [WebSocket 帧与心跳：错误码映射与重试策略（对照）](./r05-deepen-sw-04-038.md)
39. [CoAP 与 LwM2M 资源模型：抓包/日志与故障注入（抓包）](./r05-deepen-sw-04-039.md)
40. [MQTT 主题通配符与 ACL：重连退避与超时预算](./r05-deepen-sw-04-040.md)
41. [MQTT 5.0 新特性与属性：并发任务与事件循环（清单）](./r05-deepen-sw-04-041.md)
42. [证书链、SAN 与双向认证：队列/缓冲与背压（低功耗）](./r05-deepen-sw-04-042.md)
43. [MQTT 5.0 新特性与属性：寄存器/HAL/SDK 三路径（多节点）](./r05-deepen-sw-04-043.md)
44. [HTTP/1.1 请求响应与状态码：队列/缓冲与背压（验收）](./r05-deepen-sw-04-044.md)
45. [MQTT 遗嘱 LWT 与保留消息：重连退避与超时预算（弱网）](./r05-deepen-sw-04-045.md)
46. [MQTT 主题通配符与 ACL：多节点并发与队列调度（安全）](./r05-deepen-sw-04-046.md)
47. [MQTT 3.1.1 CONNECT 与 CONNACK：多节点并发与队列调度（排错）](./r05-deepen-sw-04-047.md)
