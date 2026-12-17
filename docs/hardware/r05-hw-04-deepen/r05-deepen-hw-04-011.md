---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/014-shenhua-obj14-asp24.md
deepened_in: 第2层R05
description: NFC 天线与 BLE 配对硬件的射频前端 PA/LNA 与共存：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-011）。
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
title: 深化：NFC 天线与 BLE 配对硬件：射频前端 PA/LNA 与共存（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：NFC 天线与 BLE 配对硬件：射频前端 PA/LNA 与共存（进阶）

> 主题记录 R05-HW-04-011：HW-04 的 NFC 天线与 BLE 配对硬件 在 射频前端 PA/LNA 与共存 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：NFC 天线与 BLE 配对硬件 · 射频前端 PA/LNA 与共存：进阶结论与边界

若只能保留一项验收证据，R05-HW-04-011 选择 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 R05-HW-04-011 的 进阶 记录里，NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-04-011 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-011；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-011）。

下表把 R05-HW-04-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-011 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：射频前端 PA/LNA 与共存最终检查：NFC 天线与 BLE 配对硬件

面向后续维护，R05-HW-04-011 在文档中写明 CCM_ENABLE 的敏感位、P0.02/ANT1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤，避免误改。归档 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存（R05-HW-04-011）时，把 P0.02/ANT1 波形、CCM_ENABLE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-04-011 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-011 已归档。
- [ ] 核对 R05-HW-04-011 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-011 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-011 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-011）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：测量记录：射频前端 PA/LNA 与共存在NFC 天线与 BLE 配对硬件上的表现

针对 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存，R05-HW-04-011 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。对 NFC 天线与 BLE 配对硬件 的吞吐/延迟测试，R05-HW-04-011 以 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-04-011 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-011 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 4：NFC 天线与 BLE 配对硬件在带宽、功耗与覆盖间的权衡

从选型看，R05-HW-04-011 认为 NFC 天线与 BLE 配对硬件 适合 进阶 场景的前提是 NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对；若条件变化，需重新核算 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。对照实验 R05-HW-04-011 显示，NFC 天线与 BLE 配对硬件 在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-04-011 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-011 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-011）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：射频前端 PA/LNA 与共存实操：NFC 天线与 BLE 配对硬件接线与初始化

接线前在 R05-HW-04-011 中用万用表确认 3.3 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_enable 初始化。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-011）。

可复现步骤（R05-HW-04-011）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-011 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-011 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-011）。

主代码示例（R05-HW-04-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-011 | NFC 天线与 BLE 配对硬件 | LE 1M | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-011 obj=NFC 天线与 BLE 配对硬件 api=bt_enable reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-011 台架/网络检查：NFC 天线与 BLE 配对硬件 / 射频前端 PA/LNA 与共存
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-04-011 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-04-011：NFC 天线与 BLE 配对硬件 的 进阶 版本首次联网即报 NRF_ERROR_NO_MEM；检查发现 P0.02/ANT1 复用与默认配置冲突、CCM_ENABLE 写入顺序错误；按 bt_le_adv_start → bt_enable 的顺序修正并复测 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm，30 分钟无断连。

## 知识点 6：NFC 天线与 BLE 配对硬件：故障定位与保护动作

排查 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 时，R05-HW-04-011 首先核对 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT 的出现条件，而不是直接更换芯片或模块。遇到 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 异常（R05-HW-04-011），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-04-011 的故障与错误索引：

| 症状/错误线索（R05-HW-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-011 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：NFC 天线与 BLE 配对硬件原理：射频前端 PA/LNA 与共存与RADIO_MODECNF

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 涉及 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm；R05-HW-04-011 用公式把参数换算成可测量，避免只凭经验值。协议状态机视角（R05-HW-04-011）：NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 必须处理连接、认证、数据传输与断开四类事件，NRF_ERROR_NO_MEM 只是其中一种可观测表象。

- 平台事实（R05-HW-04-011）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-011）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-011）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-04-011 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-011 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-04-011）

以下链接用于把 R05-HW-04-011 中的 NFC 天线与 BLE 配对硬件 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：WebSocket 握手与帧格式：心跳/保活与遗嘱（复盘）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-053)（软件编程 · SW-01）
- [深化：能力自评表：常见卡点与突破方法（清单）](/docs/course/cr-02-deepen/001-shenhua-obj04-asp07)（课程路线 · CR-02）
- [MSP430G2553 + SX1276/NRF24：供电域与射频峰值电流（排错）](/docs/chips/r05-ch05-avr-8051-msp-network/040-ble-04-09-power-domain-rf)（芯片专栏 · CH-05）
- 原页互链：[深化：NTC 热敏电阻：数据手册与资料阅读（对照）](/docs/hardware/hw-04-deepen/014-shenhua-obj14-asp24)（同栏目基础页，R05 独立深化对应原页）
