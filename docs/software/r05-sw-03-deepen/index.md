---
title: "中断服务程序（ISR）设计"
description: "中断服务程序（ISR）设计：共 47 篇文档"
sidebar_label: "目录"
---

# 中断服务程序（ISR）设计

> 本目录共 **47 篇**。

[← 上一目录：Rust GPIO / 中断 / 定时器与 embedded-hal / Embassy 入门](../r05-sw-02-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [TCP 拥塞控制与滑动窗口：抓包/日志与故障注入（弱网）](./r05-deepen-sw-03-001.md)
2. [TCP 状态机与异常状态：重连退避与超时预算（安全）](./r05-deepen-sw-03-002.md)
3. [ARP 解析与邻居缓存：配网状态机与凭证存储（排错）](./r05-deepen-sw-03-003.md)
4. [Socket API 与 lwIP netconn/raw：寄存器/HAL/SDK 三路径（配网）](./r05-deepen-sw-03-004.md)
5. [lwIP 协议栈结构与内存配置：并发任务与事件循环（量产）](./r05-deepen-sw-03-005.md)
6. [TCP 状态机与异常状态：并发任务与事件循环（实战）](./r05-deepen-sw-03-006.md)
7. [Socket API 与 lwIP netconn/raw：错误码映射与重试策略（复盘）](./r05-deepen-sw-03-007.md)
8. [ARP 解析与邻居缓存：多节点并发与队列调度（认证）](./r05-deepen-sw-03-008.md)
9. [lwIP 协议栈结构与内存配置：错误码映射与重试策略（进阶）](./r05-deepen-sw-03-009.md)
10. [TCP 三次握手与四次挥手：多节点并发与队列调度（对照）](./r05-deepen-sw-03-010.md)
11. [TCP 拥塞控制与滑动窗口：心跳/保活与遗嘱（抓包）](./r05-deepen-sw-03-011.md)
12. [lwIP 协议栈结构与内存配置：寄存器/HAL/SDK 三路径](./r05-deepen-sw-03-012.md)
13. [UDP 与校验和/端口复用：多节点并发与队列调度（清单）](./r05-deepen-sw-03-013.md)
14. [UDP 与校验和/端口复用：错误码映射与重试策略（低功耗）](./r05-deepen-sw-03-014.md)
15. [TCP 状态机与异常状态：数据模型与序列化（多节点）](./r05-deepen-sw-03-015.md)
16. [TCP 三次握手与四次挥手：抓包/日志与故障注入（验收）](./r05-deepen-sw-03-016.md)
17. [DHCP 四步与租约：重连退避与超时预算（低功耗）](./r05-deepen-sw-03-017.md)
18. [DNS 解析与缓存：协议帧格式与字段解析（多节点）](./r05-deepen-sw-03-018.md)
19. [ARP 解析与邻居缓存：测试台架与验收清单（验收）](./r05-deepen-sw-03-019.md)
20. [IPv4 首部与分片重组：协议帧格式与字段解析（弱网）](./r05-deepen-sw-03-020.md)
21. [TCP 三次握手与四次挥手：寄存器/HAL/SDK 三路径（安全）](./r05-deepen-sw-03-021.md)
22. [ICMP 与网络排错工具：错误码映射与重试策略（排错）](./r05-deepen-sw-03-022.md)
23. [lwIP 协议栈结构与内存配置：队列/缓冲与背压（配网）](./r05-deepen-sw-03-023.md)
24. [DHCP 四步与租约：队列/缓冲与背压（量产）](./r05-deepen-sw-03-024.md)
25. [NAT 与端口映射基础：寄存器/HAL/SDK 三路径（实战）](./r05-deepen-sw-03-025.md)
26. [TCP 重传与 RTO 计算：测试台架与验收清单（复盘）](./r05-deepen-sw-03-026.md)
27. [TCP/IP 四层模型与以太网帧封装：抓包/日志与故障注入（认证）](./r05-deepen-sw-03-027.md)
28. [ARP 解析与邻居缓存：并发任务与事件循环（进阶）](./r05-deepen-sw-03-028.md)
29. [TCP/IP 四层模型与以太网帧封装：多节点并发与队列调度（对照）](./r05-deepen-sw-03-029.md)
30. [TCP 状态机与异常状态：队列/缓冲与背压（抓包）](./r05-deepen-sw-03-030.md)
31. [ICMP 与网络排错工具：数据模型与序列化](./r05-deepen-sw-03-031.md)
32. [lwIP 协议栈结构与内存配置：跨平台抽象与移植（清单）](./r05-deepen-sw-03-032.md)
33. [Socket API 与 lwIP netconn/raw：重连退避与超时预算（抓包）](./r05-deepen-sw-03-033.md)
34. [Socket API 与 lwIP netconn/raw：队列/缓冲与背压](./r05-deepen-sw-03-034.md)
35. [MTU/MSS 与分片排错：Socket/连接状态机（清单）](./r05-deepen-sw-03-035.md)
36. [lwIP 协议栈结构与内存配置：多节点并发与队列调度（低功耗）](./r05-deepen-sw-03-036.md)
37. [TCP 三次握手与四次挥手：重连退避与超时预算（多节点）](./r05-deepen-sw-03-037.md)
38. [lwIP 协议栈结构与内存配置：内存/栈/缓冲核算（验收）](./r05-deepen-sw-03-038.md)
39. [DHCP 四步与租约：数据模型与序列化（弱网）](./r05-deepen-sw-03-039.md)
40. [TCP 拥塞控制与滑动窗口：寄存器/HAL/SDK 三路径（安全）](./r05-deepen-sw-03-040.md)
41. [DHCP 四步与租约：跨平台抽象与移植（排错）](./r05-deepen-sw-03-041.md)
42. [DNS 解析与缓存：并发任务与事件循环](./r05-deepen-sw-03-042.md)
43. [DHCP 四步与租约：协议帧格式与字段解析（量产）](./r05-deepen-sw-03-043.md)
44. [TCP 状态机与异常状态：寄存器/HAL/SDK 三路径（实战）](./r05-deepen-sw-03-044.md)
45. [DNS 解析与缓存：队列/缓冲与背压（复盘）](./r05-deepen-sw-03-045.md)
46. [TCP 重传与 RTO 计算：数据模型与序列化（认证）](./r05-deepen-sw-03-046.md)
47. [IPv4 首部与分片重组：吞吐/延迟与弱网模拟（进阶）](./r05-deepen-sw-03-047.md)
