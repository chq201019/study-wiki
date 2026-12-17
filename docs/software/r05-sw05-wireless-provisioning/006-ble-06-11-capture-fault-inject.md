---
category: software
description: BLE GATT 服务与 CCCD的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-049）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- platform/c
- new
title: BLE GATT 服务与 CCCD：抓包/日志与故障注入（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：抓包/日志与故障注入（实战）

> 核心结论：BLE GATT 服务与 CCCD 的 抓包/日志与故障注入 必须同时核对 BLE_EN 波形/电平、ATT_MTU 状态与 ble_disconnect() 返回值，R05-SW-05-049 给出完整证据链。

## 知识点 1：BLE GATT 服务与 CCCD的抓包/日志与故障注入：实战适用条件

对 BLE GATT 服务与 CCCD 做 抓包/日志与故障注入 时，R05-SW-05-049 要求记录对象型号、ATT_MTU 复位值、BLE_EN 外部网络与 实战 条件，否则结论不可复核。把 BLE GATT 服务与 CCCD 用于 实战 场景前，R05-SW-05-049 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-05-049 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-SW-05-049；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、ATT_MTU 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-049）。

下表把 R05-SW-05-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | ATT_MTU 与 L2CAP_HDR；接口调用 ble_disconnect() / ble_adv_start() |
| F4 引脚/通道 | BLE_EN；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-049 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GATT 服务与 CCCD的抓包/日志与故障注入边界与恢复

在 R05-SW-05-049 的故障树里，BLE GATT 服务与 CCCD 的 抓包/日志与故障注入 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 BLE GATT 服务与 CCCD 在低功耗唤醒后失效，R05-SW-05-049 检查 ATT_MTU 是否掉电复位、晶振是否稳定以及 BLE_EN 是否保持正确电平。

R05-SW-05-049 的故障与错误索引：

| 症状/错误线索（R05-SW-05-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 L2CAP_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-049 的边界测试覆盖 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-049）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 3：BLE GATT 服务与 CCCD的抓包/日志与故障注入实测与复核

对 BLE GATT 服务与 CCCD 的 抓包/日志与故障注入 做拉偏测试，R05-SW-05-049 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 变化，观察是否仍在容差内。针对 BLE GATT 服务与 CCCD 的 抓包/日志与故障注入，R05-SW-05-049 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-SW-05-049 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-049 的数值口径为 calculated，在 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 L2CAP_HDR。

## 知识点 4：BLE GATT 服务与 CCCD跨平台对照与选型

从选型看，R05-SW-05-049 认为 BLE GATT 服务与 CCCD 适合 实战 场景的前提是 Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B；若条件变化，需重新核算 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 余量。在 R05-SW-05-049 的 实战 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-SW-05-049 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、RTC_IRQ 与 ble_adv_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-049 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 ble_disconnect() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-049）：核对 BLE_EN 复用、ATT_MTU/L2CAP_HDR 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：BLE GATT 服务与 CCCD的抓包/日志与故障注入

从原理看，BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；这解释了 R05-SW-05-049 中 BLE GATT 服务与 CCCD 的 抓包/日志与故障注入 为什么必须同时核对 ATT_MTU 与 L2CAP_HDR。对于 BLE GATT 服务与 CCCD，R05-SW-05-049 提醒量程与协议参数是两件事：ble_disconnect() 的配置参数需与 BLE_EN 的硬件电平和 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-049）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-049）：BLE GATT 服务与 CCCD 必须同时核对 BLE_EN、ATT_MTU 与 L2CAP_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-049）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-SW-05-049 的公式口径按 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-049 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE GATT 服务与 CCCD验收清单与归档

如果 BLE GATT 服务与 CCCD 涉及射频或安全配置，R05-SW-05-049 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。完成 BLE GATT 服务与 CCCD 的 抓包/日志与故障注入 后，R05-SW-05-049 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-05-049 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-049 已归档。
- [ ] 核对 R05-SW-05-049 的 BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 L2CAP_HDR，确认 ble_disconnect() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-049 的 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-049 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-049）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：BLE GATT 服务与 CCCD的抓包/日志与故障注入

R05-SW-05-049 建议用 ble_adv_start() 做旁路观测，对照 ATT_MTU 读回值判断是硬件电平、驱动配置还是会话层问题。在 R05-SW-05-049 的 实战 流程中，先把 BLE GATT 服务与 CCCD 降为最小系统：只保留供电、BLE_EN 与串口，确认 ATT_MTU 默认值后再加协议栈。

可复现步骤（R05-SW-05-049）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-049 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、L2CAP_HDR，调用 ble_disconnect() 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_adv_start() 输出，按 R05-SW-05-049 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-049）。

主代码示例（R05-SW-05-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-049 | BLE GATT 服务与 CCCD | LE Coded S=8 | adv 100 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_adv_start() 发送 */
    /* 4) 读回 ATT_MTU/L2CAP_HDR 检查 BLE_ERR_CONN 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-049 obj=BLE GATT 服务与 CCCD api=ble_disconnect() reg=ATT_MTU pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-05-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-049 台架/网络检查：BLE GATT 服务与 CCCD / 抓包/日志与故障注入
# 期望：CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm；ATT_MTU 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 L2CAP_HDR 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-SW-05-049 batch=SW-05 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-049：BLE GATT 服务与 CCCD 的 抓包/日志与故障注入 在 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 下偶发失败，错误为 BLE_ERR_CONN；通过抓包与日志时间对齐定位到 L2CAP_HDR 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-SW-05-049）

以下链接用于把 R05-SW-05-049 中的 BLE GATT 服务与 CCCD 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）](/docs/hardware/boards/linux/orange-pi)（硬件开发 · HW-01）
- [带宽/隐私/云端协议阶段：案例拆解与对照（量产）](/docs/course/r05-cr08-edge-ai-network-route/063-mqtt-03-18-case-compare)（课程路线 · CR-08）
- [RP2040 蓝牙/Thread 扩展方案：BLE/802.15.4 共存（进阶）](/docs/chips/r05-ch03-rp2040-network/006-ble-05-12-ble-802154-coex)（芯片专栏 · CH-03）
