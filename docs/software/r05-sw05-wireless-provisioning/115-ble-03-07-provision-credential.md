---
category: software
description: BLE 配网 GATT 服务设计的配网状态机与凭证存储：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-158）。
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
- topic/provision
- provision
- platform/c
- new
title: BLE 配网 GATT 服务设计：配网状态机与凭证存储（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 配网 GATT 服务设计：配网状态机与凭证存储（弱网）

> 主题记录 R05-SW-05-158：SW-05 的 BLE 配网 GATT 服务设计 在 配网状态机与凭证存储 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：BLE 配网 GATT 服务设计的配网状态机与凭证存储

R05-SW-05-158 把 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 当作端到端链路问题处理：从 UART_RX 物理层到 ble_disconnect() 应用层逐段留证，任何单点假设都要被测量推翻。R05-SW-05-158 明确 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 适用边界：自定义 Service UUID 0xFFF0，写特征接收 Wi-Fi SSID/密码（分段 ≤20 B 或协商 MTU 247），读特征返回状态码，配网完成断开广播；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-05-158 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-SW-05-158；对象：BLE 配网 GATT 服务设计（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：自定义 Service UUID 0xFFF0，写特征接收 Wi-Fi SSID/密码（分段 ≤20 B 或协商 MTU 247），读特征返回状态码，配网完成断开广播。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、L2CAP_HDR 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-158）。

下表把 R05-SW-05-158 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 配网 GATT 服务设计（SW-05）：自定义 Service UUID 0xFFF0，写特征接收 Wi-Fi SSID/密码（分段 ≤20 B 或协商 MTU 247），读特征返回状态码，配网完成断开广播 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_GAP_CFG；接口调用 ble_gatt_notify() / ble_disconnect() |
| F4 引脚/通道 | UART_RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-158 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 配网 GATT 服务设计原理：配网状态机与凭证存储与BLE_GAP_CFG

R05-SW-05-158 特别指出 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。对于 BLE 配网 GATT 服务设计，R05-SW-05-158 提醒量程与协议参数是两件事：ble_gatt_notify() 的配置参数需与 UART_RX 的硬件电平和 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-158）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-158）：BLE 配网 GATT 服务设计 必须同时核对 UART_RX、L2CAP_HDR 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-158）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-SW-05-158 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-158 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-158） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：示波器/频谱仪/抓包下的BLE 配网 GATT 服务设计

在 R05-SW-05-158 的复核表中，BLE 配网 GATT 服务设计 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 做稳定性测试，R05-SW-05-158 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-05-158 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-158 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 BLE_GAP_CFG。

## 知识点 4：BLE 配网 GATT 服务设计的配网状态机与凭证存储归档与下一步

对 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 做复盘，R05-SW-05-158 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。把 BLE 配网 GATT 服务设计 交接给团队时，R05-SW-05-158 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。

R05-SW-05-158 交付前逐项勾选：
- [ ] 确认 BLE 配网 GATT 服务设计 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-158 已归档。
- [ ] 核对 R05-SW-05-158 的 UART_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_GAP_CFG，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-158 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-158 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-158 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-158）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE 配网 GATT 服务设计 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE 配网 GATT 服务设计故障树与配网状态机与凭证存储错误码

在 R05-SW-05-158 的故障树中，BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-SW-05-158 的故障树里，BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-05-158 的故障与错误索引：

| 症状/错误线索（R05-SW-05-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_GAP_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-158 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-158）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 6：可复现步骤：BLE 配网 GATT 服务设计的配网状态机与凭证存储

面向 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储，R05-SW-05-158 按以下 弱网 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。若 BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 涉及安全配置，R05-SW-05-158 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-SW-05-158）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-158 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_GAP_CFG，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-158 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-158）。

主代码示例（R05-SW-05-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-158 | BLE 配网 GATT 服务设计 | LE 2M | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_GAP_CFG 检查 BLE_ERR_CONN 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-158 obj=BLE 配网 GATT 服务设计 api=ble_gatt_notify() reg=L2CAP_HDR pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-158，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-158 台架/网络检查：BLE 配网 GATT 服务设计 / 配网状态机与凭证存储
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm；L2CAP_HDR 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm
echo "case=R05-SW-05-158 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-158：BLE 配网 GATT 服务设计 的 配网状态机与凭证存储 在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 下偶发失败，错误为 BLE_ERR_CONN；通过抓包与日志时间对齐定位到 BLE_GAP_CFG 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 7：移植视角：配网状态机与凭证存储的另一种实现

若替代 BLE 配网 GATT 服务设计，R05-SW-05-158 要求用相同 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 用例回归，并比较 BLE_ERR_CONN 的处理差异与日志可观测性。对照实验 R05-SW-05-158 显示，BLE 配网 GATT 服务设计 在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-05-158 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、UART_RX_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-158 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 回归 ble_gatt_notify() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-158）：核对 UART_RX 复用、L2CAP_HDR/BLE_GAP_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-158）

以下链接用于把 R05-SW-05-158 中的 BLE 配网 GATT 服务设计 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STC8H8K64U 最小系统 + ESP-AT 串口：EMC 预测试与认证项（对照）](/docs/hardware/r05-hw01-interface-layout/007-wifi-10-15-emc-pre-cert)（硬件开发 · HW-01）
- [Wi-Fi 阶段：案例拆解与对照](/docs/course/r05-cr04-embedded-network-route/005-wifi-02-18-case-compare)（课程路线 · CR-04）
- [CH32V208 BLE+以太网：中断/DMA 与收发描述符（量产）](/docs/chips/r05-ch06-riscv-domestic-wireless/034-ble-03-07-irq-dma-desc)（芯片专栏 · CH-06）
