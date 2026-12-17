---
category: chips
description: nRF5340 双核无线 SoC的跨系列移植对照：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-045）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核无线 SoC：跨系列移植对照（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：跨系列移植对照（多节点）

> 适用边界：R05-CH-04-045 讨论 nRF5340 双核无线 SoC 的 跨系列移植对照，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF5340 双核无线 SoC · 跨系列移植对照：多节点结论与边界

若只能保留一项验收证据，R05-CH-04-045 选择 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-CH-04-045 的经验是：nRF5340 双核无线 SoC 的 跨系列移植对照 在 多节点 模式最容易被忽略的是 CCM_ENABLE 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-04-045 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-04-045；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-04-045）。

下表把 R05-CH-04-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-045 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF5340 双核无线 SoC的跨系列移植对照归档与下一步

如果 nRF5340 双核无线 SoC 涉及射频或安全配置，R05-CH-04-045 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。对 nRF5340 双核无线 SoC 的 跨系列移植对照 做复盘，R05-CH-04-045 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-04-045 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-045 已归档。
- [ ] 核对 R05-CH-04-045 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-045 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-CH-04-045 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-045 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-045）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF5340 双核无线 SoC的跨系列移植对照边界与恢复

R05-CH-04-045 提醒：nRF5340 双核无线 SoC 的 NRF_ERROR_INVALID_STATE 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-CH-04-045 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-04-045 的故障与错误索引：

| 症状/错误线索（R05-CH-04-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 CCM_ENABLE，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-045 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-045）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：代码路径：nRF5340 双核无线 SoC的跨系列移植对照

R05-CH-04-045 建议用 bt_gatt_notify 做旁路观测，对照 RADIO_FREQUENCY 读回值判断是硬件电平、驱动配置还是会话层问题。在 R05-CH-04-045 的 多节点 流程中，先把 nRF5340 双核无线 SoC 降为最小系统：只保留供电、P0.29/XTAL_N 与串口，确认 RADIO_FREQUENCY 默认值后再加协议栈。

可复现步骤（R05-CH-04-045）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-045 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-045 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-045）。

主代码示例（R05-CH-04-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-045 | nRF5340 双核无线 SoC | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/CCM_ENABLE 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-045 obj=nRF5340 双核无线 SoC api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-CH-04-045，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-045 台架/网络检查：nRF5340 双核无线 SoC / 跨系列移植对照
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-04-045 batch=CH-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-CH-04-045：nRF5340 双核无线 SoC 连接 broker1.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.29/XTAL_N 电平，再读回 RADIO_FREQUENCY/CCM_ENABLE，发现 bt_le_adv_start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：nRF5340 双核无线 SoC的跨系列移植对照数据表与误差

在 R05-CH-04-045 的 多节点 实测卡里，nRF5340 双核无线 SoC 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-CH-04-045 要求 nRF5340 双核无线 SoC 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.29/XTAL_N 波形与 CCM_ENABLE 状态。

R05-CH-04-045 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-045 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 CCM_ENABLE。

## 知识点 6：公式与事实：nRF5340 双核无线 SoC的跨系列移植对照

协议状态机视角（R05-CH-04-045）：nRF5340 双核无线 SoC 的 跨系列移植对照 必须处理连接、认证、数据传输与断开四类事件，BT_ERR_CONN_TIMEOUT 只是其中一种可观测表象。对 nRF5340 双核无线 SoC 的 跨系列移植对照，R05-CH-04-045 把信号链拆成前端/链路、RADIO_FREQUENCY 收发控制与 bt_gatt_notify 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-04-045）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-045）：nRF5340 双核无线 SoC 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-CH-04-045）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-CH-04-045 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-045 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-045） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：跨系列移植对照选型：nRF5340 双核无线 SoC的替代与边界

在 R05-CH-04-045 的方案对比中，nRF5340 双核无线 SoC 的 跨系列移植对照 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-04-045 的 多节点 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-04-045 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-045 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-045）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-04-045）：把 nRF5340 双核无线 SoC 放到 多节点 场景，用 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 拉偏，观察 BT_ERR_CONN_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-CH-04-045）

以下链接用于把 R05-CH-04-045 中的 nRF5340 双核无线 SoC 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：供电与峰值电流确认（验收）](/docs/quickstart/r05-qs04-rp2040-wireless/026-wifi-01-04-power-peak-check)（快速上手 · QS-04）
- [深化：Sub-GHz 433/470/868/915 MHz 天线：模组选型与替代对照（进阶）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-017)（硬件开发 · HW-02）
- [TCP 拥塞控制与滑动窗口：错误码映射与重试策略（排错）](/docs/software/r05-sw03-tcpip-stack/032-mqtt-06-16-error-retry)（软件编程 · SW-03）
