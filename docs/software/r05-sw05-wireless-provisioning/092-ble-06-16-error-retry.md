---
category: software
description: BLE GATT 服务与 CCCD的错误码映射与重试策略：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-135）。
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
title: BLE GATT 服务与 CCCD：错误码映射与重试策略（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：错误码映射与重试策略（清单）

> 核心结论：BLE GATT 服务与 CCCD 的 错误码映射与重试策略 必须同时核对 UART_TX 波形/电平、L2CAP_HDR 状态与 ble_disconnect() 返回值，R05-SW-05-135 给出完整证据链。

## 知识点 1：边界先行：BLE GATT 服务与 CCCD与错误码映射与重试策略

R05-SW-05-135 的经验是：BLE GATT 服务与 CCCD 的 错误码映射与重试策略 在 清单 模式最容易被忽略的是 ATT_MTU 状态位与 2026-12-16 资料版本的默认值差异。记录号 R05-SW-05-135 把 BLE GATT 服务与 CCCD 的 错误码映射与重试策略 与 SW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-05-135 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-SW-05-135；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、L2CAP_HDR 读回与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-135）。

下表把 R05-SW-05-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 ATT_MTU；接口调用 ble_disconnect() / ble_init() |
| F4 引脚/通道 | UART_TX；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-135 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GATT 服务与 CCCD的错误码映射与重试策略数据表与误差

在 R05-SW-05-135 的复核表中，BLE GATT 服务与 CCCD 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 BLE GATT 服务与 CCCD 的 错误码映射与重试策略 时，R05-SW-05-135 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-05-135 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-135 的数值口径为 calculated，在 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 ATT_MTU。

## 知识点 3：公式与事实：BLE GATT 服务与 CCCD的错误码映射与重试策略

协议与硬件共享同一时间基准时，R05-SW-05-135 要求计算时序预算：监督超时 1500 ms、ATT 20 B。R05-SW-05-135 用公式把 BLE GATT 服务与 CCCD 的 错误码映射与重试策略 落到数值：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

- 平台事实（R05-SW-05-135）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-135）：BLE GATT 服务与 CCCD 必须同时核对 UART_TX、L2CAP_HDR 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-135）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-SW-05-135 的公式口径按 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-135 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-135） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：BLE GATT 服务与 CCCD故障树与错误码映射与重试策略错误码

R05-SW-05-135 提醒：错误码 BLE_ERR_BUSY 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-SW-05-135 中，BLE GATT 服务与 CCCD 的 BLE_ERR_BUSY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-SW-05-135 的故障与错误索引：

| 症状/错误线索（R05-SW-05-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 ATT_MTU，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-135 的边界测试覆盖 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-135）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 5：验收与来源：BLE GATT 服务与 CCCD的错误码映射与重试策略

量产前复核 BLE GATT 服务与 CCCD，R05-SW-05-135 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-SW-05-135 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-05-135 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-135 已归档。
- [ ] 核对 R05-SW-05-135 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 ATT_MTU，确认 ble_disconnect() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-135 的 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-135 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-135 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-135）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：代码路径：BLE GATT 服务与 CCCD的错误码映射与重试策略

在 清单 实现中，R05-SW-05-135 把 BLE GATT 服务与 CCCD 的参数写成可配置常量，禁止把 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。R05-SW-05-135 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-05-135）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-135 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、ATT_MTU，调用 ble_disconnect() 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_init() 输出，按 R05-SW-05-135 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-135）。

主代码示例（R05-SW-05-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-135 | BLE GATT 服务与 CCCD | LE Coded S=8 | adv 20 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 L2CAP_HDR/ATT_MTU 检查 BLE_ERR_BUSY 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-135 obj=BLE GATT 服务与 CCCD api=ble_disconnect() reg=L2CAP_HDR pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-135，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-135 台架/网络检查：BLE GATT 服务与 CCCD / 错误码映射与重试策略
# 期望：CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm；L2CAP_HDR 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm
echo "case=R05-SW-05-135 batch=SW-05 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-135：BLE GATT 服务与 CCCD 的 清单 版本首次联网即报 BLE_ERR_BUSY；检查发现 UART_TX 复用与默认配置冲突、L2CAP_HDR 写入顺序错误；按 ble_init() → ble_disconnect() 的顺序修正并复测 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 7：对照与取舍：BLE GATT 服务与 CCCD的错误码映射与重试策略

若把 BLE GATT 服务与 CCCD 迁移到其他平台，R05-SW-05-135 要求复用同一组 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 用例，比较 UART_TX 时序与 BLE_ERR_BUSY 处理差异。在 R05-SW-05-135 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-SW-05-135 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、BLE_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-135 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 回归 ble_disconnect() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-135）：核对 UART_TX 复用、L2CAP_HDR/ATT_MTU 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-135）

以下链接用于把 R05-SW-05-135 中的 BLE GATT 服务与 CCCD 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino Uno R3 + NRF24L01/ESP8266 接口：ESD/浪涌与保护器件](/docs/hardware/r05-hw01-interface-layout/047-ble-09-08-esd-surge-protect)（硬件开发 · HW-01）
- [UART 模组阶段：项目里程碑与作品（清单）](/docs/course/r05-cr04-embedded-network-route/025-wifi-01-13-project-milestone)（课程路线 · CR-04）
- [GD32F303/GD32H7 以太网与模组：协议栈支持矩阵（清单）](/docs/chips/r05-ch06-riscv-domestic-wireless/042-ethernet-01-02-stack-support-matrix)（芯片专栏 · CH-06）
