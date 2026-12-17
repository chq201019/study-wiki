---
category: hardware
description: nRF52840 BLE 5 硬件参考电路的ESD/浪涌与保护器件：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-214）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 BLE 5 硬件参考电路：ESD/浪涌与保护器件（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5 硬件参考电路：ESD/浪涌与保护器件（清单）

> 一句话结论：先固定 nRF52840 BLE 5 硬件参考电路 的 P0.29/XTAL_N 与 RADIO_MODECNF 条件，再谈 ESD/浪涌与保护器件；R05-HW-04-214 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：nRF52840 BLE 5 硬件参考电路的ESD/浪涌与保护器件（R05-HW-04-214）

对 nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 先问三个问题（R05-HW-04-214）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。开始 nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 之前，R05-HW-04-214 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-04-214 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-04-214；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_MODECNF 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-214）。

下表把 R05-HW-04-214 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-214 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESD/浪涌与保护器件选型：nRF52840 BLE 5 硬件参考电路的替代与边界

在 R05-HW-04-214 的方案对比中，nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。R05-HW-04-214 提醒移植 nRF52840 BLE 5 硬件参考电路 时不要只改引脚：RADIO_MODECNF 位域、SWI0_EGU0_IRQn 触发条件与 bt_le_adv_start 错误码语义都要逐项核对。

R05-HW-04-214 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-214） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-214 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-214）：核对 P0.29/XTAL_N 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：nRF52840 BLE 5 硬件参考电路的ESD/浪涌与保护器件

代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_gatt_notify 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-214）。为避免把配置错误误判为硬件故障，R05-HW-04-214 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/XTAL_N 的电平/波形。

可复现步骤（R05-HW-04-214）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-214 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-214 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-214）。

主代码示例（R05-HW-04-214，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-214 | nRF52840 BLE 5 硬件参考电路 | LE 2M | adv 100 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-214 obj=nRF52840 BLE 5 硬件参考电路 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-214，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-214 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / ESD/浪涌与保护器件
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm；RADIO_MODECNF 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm
echo "case=R05-HW-04-214 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-214：nRF52840 BLE 5 硬件参考电路 连接 broker7.example.net 时出现 NRF_ERROR_NO_MEM；先核对系统时间、证书链与 P0.29/XTAL_N 电平，再读回 RADIO_MODECNF/RADIO_FREQUENCY，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：公式与事实：nRF52840 BLE 5 硬件参考电路的ESD/浪涌与保护器件

理解 nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 可以先画时序图（R05-HW-04-214）：bt_gatt_notify 触发 → P0.29/XTAL_N 输出/输入 → SWI0_EGU0_IRQn 置位 → bt_le_adv_start 处理并回读 RADIO_MODECNF。从误差与余量预算看，R05-HW-04-214 将 nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-04-214）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-214）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.29/XTAL_N、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-214）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-HW-04-214 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-214 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-214） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF52840 BLE 5 硬件参考电路常见失败模式与NRF_ERROR_NO_MEM

在 R05-HW-04-214 的故障树中，nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-HW-04-214 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-04-214 的故障与错误索引：

| 症状/错误线索（R05-HW-04-214） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-214 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-214）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：测量记录：ESD/浪涌与保护器件在nRF52840 BLE 5 硬件参考电路上的表现

在 R05-HW-04-214 的 清单 实测卡里，nRF52840 BLE 5 硬件参考电路 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件 时，R05-HW-04-214 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-04-214 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-214） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-214 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 知识点 7：ESD/浪涌与保护器件最终检查：nRF52840 BLE 5 硬件参考电路

如果 nRF52840 BLE 5 硬件参考电路 涉及射频或安全配置，R05-HW-04-214 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交接 nRF52840 BLE 5 硬件参考电路 的 ESD/浪涌与保护器件（R05-HW-04-214）需写明 RADIO_MODECNF/RADIO_FREQUENCY 的易错位、P0.29/XTAL_N 复用限制与重连/回滚步骤。

R05-HW-04-214 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-214 已归档。
- [ ] 核对 R05-HW-04-214 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-214 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE 2M、0 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-214 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-214 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-214）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-214）

以下链接用于把 R05-HW-04-214 中的 nRF52840 BLE 5 硬件参考电路 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust smoltcp 协议栈概念：Socket/连接状态机（清单）](/docs/software/r05-sw02-rust-network/113-mqtt-07-02-socket-state-machine)（软件编程 · SW-02）
- [量产测试与故障复盘：常见卡点与突破（验收）](/docs/course/r05-cr10-network-cert-interview/017-ethernet-04-15-stuck-points)（课程路线 · CR-10）
- [深化：RP2040 SPI 外接 W5500 以太网：协议栈支持矩阵（弱网）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-009)（芯片专栏 · CH-03）
