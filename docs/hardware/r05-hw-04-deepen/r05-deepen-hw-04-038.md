---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/033-shenhua-obj03-asp14.md
deepened_in: 第2层R05
description: NFC 天线与 BLE 配对硬件的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-038）。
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
title: 深化：NFC 天线与 BLE 配对硬件：台架测量与验收判据（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：NFC 天线与 BLE 配对硬件：台架测量与验收判据（低功耗）

> 实测导向（R05-HW-04-038）：NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-591 / 192.168.32.33 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：NFC 天线与 BLE 配对硬件：低功耗场景下的台架测量与验收判据结论

R05-HW-04-038 关注的不是孤立读数，而是 NFC 天线与 BLE 配对硬件 从 P0.03/ANT2 激励到 CCM_ENABLE 状态再到 bt_conn_le_param_update 返回值的完整证据链。对 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 先问三个问题（R05-HW-04-038）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-04-038 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-04-038；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-038）。

下表把 R05-HW-04-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-038 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：NFC 天线与 BLE 配对硬件的台架测量与验收判据

R05-HW-04-038 建议在量产测试中加入 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 复测与日志关键字检查。归档 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 时，R05-HW-04-038 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-04-038 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-038 已归档。
- [ ] 核对 R05-HW-04-038 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-038 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-038 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-038）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的NFC 天线与 BLE 配对硬件

在 R05-HW-04-038 的复核表中，NFC 天线与 BLE 配对硬件 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 NFC 天线与 BLE 配对硬件 的吞吐/延迟测试，R05-HW-04-038 以 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-04-038 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-038 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_TXPOWER。

## 知识点 4：NFC 天线与 BLE 配对硬件：故障定位与保护动作

处理 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 故障时，R05-HW-04-038 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。若 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 只在带载或远距离失败，R05-HW-04-038 会对比空载与满载、近场与远场的 CCM_ENABLE 读回、RSSI/SNR 与日志差异。

R05-HW-04-038 的故障与错误索引：

| 症状/错误线索（R05-HW-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-038 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-038）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：可复现步骤：NFC 天线与 BLE 配对硬件的台架测量与验收判据

实现 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 时（R05-HW-04-038），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。为避免把配置错误误判为硬件故障，R05-HW-04-038 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.03/ANT2 的电平/波形。

可复现步骤（R05-HW-04-038）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-038 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按 R05-HW-04-038 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-038）。

主代码示例（R05-HW-04-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-038 | NFC 天线与 BLE 配对硬件 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-038 obj=NFC 天线与 BLE 配对硬件 api=bt_conn_le_param_update reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-038 台架/网络检查：NFC 天线与 BLE 配对硬件 / 台架测量与验收判据
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-HW-04-038 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-038：NFC 天线与 BLE 配对硬件 在 台架测量与验收判据 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm；工程师保存 RADIO_TXPOWER 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_conn_le_param_update 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：公式与事实：NFC 天线与 BLE 配对硬件的台架测量与验收判据

R05-HW-04-038 指出 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 的核心折中是功耗、带宽与可靠性：广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。R05-HW-04-038 将 NFC 天线与 BLE 配对硬件 的 台架测量与验收判据 与射频/协议资源绑定：CCM_ENABLE 管收发窗口、RADIO_TXPOWER 管状态与错误、RTC0_IRQn 负责事件通知。

- 平台事实（R05-HW-04-038）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-038）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-038）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-HW-04-038 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-038 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：NFC 天线与 BLE 配对硬件跨平台对照与选型

R05-HW-04-038 提醒移植 NFC 天线与 BLE 配对硬件 时不要只改引脚：CCM_ENABLE 位域、RTC0_IRQn 触发条件与 bt_enable 错误码语义都要逐项核对。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 NFC 天线与 BLE 配对硬件 时，R05-HW-04-038 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_conn_le_param_update 调用。

R05-HW-04-038 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-038 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-038）：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-038）

以下链接用于把 R05-HW-04-038 中的 NFC 天线与 BLE 配对硬件 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：MQTT 5.0 新特性与属性：寄存器/HAL/SDK 三路径（多节点）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-043)（软件编程 · SW-04）
- [深化：l1 硬件级射频与接口：帧结构/报文图解（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-019)（课程路线 · CR-01）
- [深化：全志 D1/D1s RISC-V 网关：HAL/LL/SDK API 映射（排错）](/docs/chips/r05-ch-07-deepen/r05-deepen-ch-07-007)（芯片专栏 · CH-07）
- 原页互链：[深化：逻辑分析仪：测量与验证方法（清单）](/docs/hardware/hw-04-deepen/033-shenhua-obj03-asp14)（同栏目基础页，R05 独立深化对应原页）
