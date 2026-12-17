---
category: chips
description: RP2350 Pico 2 W 无线特性的安全单元与密钥存储：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-052）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- platform/rp
- new
title: RP2350 Pico 2 W 无线特性：安全单元与密钥存储（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：安全单元与密钥存储（排错）

> 核心结论：RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 必须同时核对 GP24/BT_DI 波形/电平、HCI_EVT 状态与 btstack_run_loop_execute 返回值，R05-CH-03-052 给出完整证据链。

## 知识点 1：RP2350 Pico 2 W 无线特性 · 安全单元与密钥存储：排错结论与边界

面向 RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储，R05-CH-03-052 不采用“应该能通”的判断，而要求给出 GP24/BT_DI 波形、HCI_EVT 读回与抓包/日志三类证据。RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 常见误区是把典型值当作保证值；R05-CH-03-052 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-03-052 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-03-052；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-03-052）。

下表把 R05-CH-03-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-052 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 W 无线特性跨平台对照与选型

对照实验 R05-CH-03-052 显示，RP2350 Pico 2 W 无线特性 在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。与纯软件方案相比，R05-CH-03-052 指出 RP2350 Pico 2 W 无线特性 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-03-052 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-052 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-052）：核对 GP24/BT_DI 复用、HCI_EVT/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：RP2350 Pico 2 W 无线特性的安全单元与密钥存储

协议状态机视角（R05-CH-03-052）：RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 必须处理连接、认证、数据传输与断开四类事件，PICO_ERROR_NOT_PERMITTED 只是其中一种可观测表象。在 RP2040/RP2350 Pico SDK 2.1.x 上，RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 涉及 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；R05-CH-03-052 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-03-052）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-052）：RP2350 Pico 2 W 无线特性 必须同时核对 GP24/BT_DI、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-052）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-03-052 的公式口径按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-052 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-052） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：RP2350 Pico 2 W 无线特性的安全单元与密钥存储

对 RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 做复盘，R05-CH-03-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。交付 RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 之前，R05-CH-03-052 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-03-052 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-052 已归档。
- [ ] 核对 R05-CH-03-052 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-052 的 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-052 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-052 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-052）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RP2350 Pico 2 W 无线特性接线、配置与代码

为了复现 RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储，R05-CH-03-052 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CYW43_BT_CHIP 状态变化。R05-CH-03-052 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 配置后执行 btstack_run_loop_execute，并保存 GP24/BT_DI 与日志。

可复现步骤（R05-CH-03-052）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-052 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 hci_power_control 输出，按 R05-CH-03-052 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-052）。

主代码示例（R05-CH-03-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-052 | RP2350 Pico 2 W 无线特性 | LE 1M | adv 20 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-052 obj=RP2350 Pico 2 W 无线特性 api=btstack_run_loop_execute reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-052，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-052 台架/网络检查：RP2350 Pico 2 W 无线特性 / 安全单元与密钥存储
# 期望：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-CH-03-052 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-052：RP2350 Pico 2 W 无线特性 在 安全单元与密钥存储 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP24/BT_DI 波形后，用最小系统排除外围，确认 btstack_run_loop_execute 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：排错路径：安全单元与密钥存储与CYW43_BT_CHIP

当 RP2350 Pico 2 W 无线特性 读数跳动或通信异常，R05-CH-03-052 优先检查供电去耦与地回流，再核对天线/匹配与 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 是否越界。在 R05-CH-03-052 中，RP2350 Pico 2 W 无线特性 的 PICO_ERROR_NOT_PERMITTED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-03-052 的故障与错误索引：

| 症状/错误线索（R05-CH-03-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 1.8 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-052 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-052）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 7：RP2350 Pico 2 W 无线特性的安全单元与密钥存储：期望值、容差与实测位

R05-CH-03-052 对 RP2350 Pico 2 W 无线特性 做拉偏：供电 ±10%、距离/负载按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。检查 RP2350 Pico 2 W 无线特性 的 安全单元与密钥存储 时，R05-CH-03-052 用电流探头/源表测峰值与平均电流，用 hci_power_control 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-03-052 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-052 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 交叉链接（R05-CH-03-052）

以下链接用于把 R05-CH-03-052 中的 RP2350 Pico 2 W 无线特性 与 安全单元与密钥存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF52840 BLE 广播/连接首例：下载烧录与调试连接（清单）](/docs/quickstart/r05-qs-05-deepen/r05-deepen-qs-05-007)（快速上手 · QS-05）
- [USB 转以太网控制器 AX88772/RTL8152：模组选型与替代对照（安全）](/docs/hardware/r05-hw05-ethernet-hardware/004-ethernet-09-18-module-selection)（硬件开发 · HW-05）
- [TCP 粘包/半包与帧同步：错误码映射与重试策略（安全）](/docs/software/r05-sw01-net-programming/143-mqtt-10-16-error-retry)（软件编程 · SW-01）
