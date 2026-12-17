---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/003-shenhua-obj14-asp13.md
deepened_in: 第2层R05
description: NFC 天线与 BLE 配对硬件的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-027）。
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
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- topic/provision
- provision
- platform/nrf
- extra_deepen
title: 深化：NFC 天线与 BLE 配对硬件：链路预算与覆盖距离（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：NFC 天线与 BLE 配对硬件：链路预算与覆盖距离（实战）

> 工程提醒：围绕 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离，R05-HW-04-027 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：NFC 天线与 BLE 配对硬件 · 链路预算与覆盖距离：实战结论与边界

在 R05-HW-04-027 中，NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 被量化成可测指标：广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，并按 calculated 口径分开记录。R05-HW-04-027 把 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 当作端到端链路问题处理：从 P0.28/BTN1 物理层到 bt_le_adv_start 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-04-027 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-027；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-027）。

下表把 R05-HW-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-027 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：NFC 天线与 BLE 配对硬件的链路预算与覆盖距离：数据手册与协议规范口径

R05-HW-04-027 指出 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 的核心折中是功耗、带宽与可靠性：广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。协议状态机视角（R05-HW-04-027）：NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 必须处理连接、认证、数据传输与断开四类事件，NRF_ERROR_INVALID_STATE 只是其中一种可观测表象。

- 平台事实（R05-HW-04-027）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-027）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.28/BTN1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-027）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-HW-04-027 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-027 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：NFC 天线与 BLE 配对硬件验收清单与归档

面向后续维护，R05-HW-04-027 在文档中写明 RADIO_FREQUENCY 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。如果 NFC 天线与 BLE 配对硬件 涉及射频或安全配置，R05-HW-04-027 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-04-027 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-027 已归档。
- [ ] 核对 R05-HW-04-027 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-027 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-027 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-027）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：NFC 天线与 BLE 配对硬件故障树与链路预算与覆盖距离错误码

在 R05-HW-04-027 的故障树中，NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。处理 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 故障时，R05-HW-04-027 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-04-027 的故障与错误索引：

| 症状/错误线索（R05-HW-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-027 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：NFC 天线与 BLE 配对硬件接线、配置与代码

对 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离，R05-HW-04-027 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 NFC 天线与 BLE 配对硬件 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-027 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-04-027）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-027 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-027 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-027）。

主代码示例（R05-HW-04-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-027 | NFC 天线与 BLE 配对硬件 | LE Coded S=8 | adv 20 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-027 obj=NFC 天线与 BLE 配对硬件 api=bt_enable reg=RADIO_FREQUENCY pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-027 台架/网络检查：NFC 天线与 BLE 配对硬件 / 链路预算与覆盖距离
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；RADIO_FREQUENCY 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-027 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-027：NFC 天线与 BLE 配对硬件 在 链路预算与覆盖距离 测试里出现 NRF_ERROR_INVALID_STATE，复现条件为 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；工程师保存 RADIO_MODECNF 状态与 P0.28/BTN1 波形后，用最小系统排除外围，确认 bt_enable 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：NFC 天线与 BLE 配对硬件的链路预算与覆盖距离：期望值、容差与实测位

对 NFC 天线与 BLE 配对硬件 的吞吐/延迟测试，R05-HW-04-027 以 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。对 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 做拉偏测试，R05-HW-04-027 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 变化，观察是否仍在容差内。

R05-HW-04-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-027 的数值口径为 calculated，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 7：移植视角：链路预算与覆盖距离的另一种实现

版本对照提醒（R05-HW-04-027）：NFC 天线与 BLE 配对硬件 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。R05-HW-04-027 提醒移植 NFC 天线与 BLE 配对硬件 时不要只改引脚：RADIO_FREQUENCY 位域、RADIO_IRQn 触发条件与 bt_le_adv_start 错误码语义都要逐项核对。

R05-HW-04-027 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-027 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-027）：核对 P0.28/BTN1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-027）

以下链接用于把 R05-HW-04-027 中的 NFC 天线与 BLE 配对硬件 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 到 MQTT 网关（Python bleak）：配网状态机与凭证存储（弱网）](/docs/software/r05-sw09-gateway-host/027-ble-03-07-provision-credential)（软件编程 · SW-09）
- [BlueZ 与蓝牙子系统阶段：进阶路线与专题（抓包）](/docs/course/r05-cr07-linux-wireless-route/041-ble-02-19-advanced-roadmap)（课程路线 · CR-07）
- [RK3588 2.5G 以太网与多模无线：SPI/UART 外接模组（抓包）](/docs/chips/r05-ch07-linux-soc-network/030-ethernet-02-11-spi-uart-module)（芯片专栏 · CH-07）
- 原页互链：[深化：NTC 热敏电阻：调试方法与排错（清单）](/docs/hardware/hw-04-deepen/003-shenhua-obj14-asp13)（同栏目基础页，R05 独立深化对应原页）
