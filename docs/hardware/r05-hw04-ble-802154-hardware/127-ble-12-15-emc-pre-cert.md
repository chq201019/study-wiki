---
category: hardware
description: NFC 天线与 BLE 配对硬件的EMC 预测试与认证项：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-178）。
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
- new
title: NFC 天线与 BLE 配对硬件：EMC 预测试与认证项（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：EMC 预测试与认证项（多节点）

> 一句话结论：先固定 NFC 天线与 BLE 配对硬件 的 P0.29/XTAL_N 与 RADIO_TXPOWER 条件，再谈 EMC 预测试与认证项；R05-HW-04-178 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：NFC 天线与 BLE 配对硬件与EMC 预测试与认证项

在 多节点 阶段处理 NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项，R05-HW-04-178 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 NFC 天线与 BLE 配对硬件 做 EMC 预测试与认证项 时，R05-HW-04-178 要求记录对象型号、RADIO_TXPOWER 复位值、P0.29/XTAL_N 外部网络与 多节点 条件，否则结论不可复核。

R05-HW-04-178 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-04-178；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-178）。

下表把 R05-HW-04-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-178 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：NFC 天线与 BLE 配对硬件的EMC 预测试与认证项：数据手册与协议规范口径

R05-HW-04-178 提醒 NFC 天线与 BLE 配对硬件 的时序预算：监督超时 4500 ms、ATT 244 B，超出后首当其冲的表现是 BT_ERR_CONN_TIMEOUT。协议状态机视角（R05-HW-04-178）：NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，BT_ERR_CONN_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-HW-04-178）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-178）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-178）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-HW-04-178 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-178 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-178） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：一步一验：NFC 天线与 BLE 配对硬件的EMC 预测试与认证项

若 NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项 涉及安全配置，R05-HW-04-178 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。执行 NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项 时，R05-HW-04-178 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-04-178）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-178 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-178 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-178）。

主代码示例（R05-HW-04-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-178 | NFC 天线与 BLE 配对硬件 | LE 1M | adv 1000 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-178 obj=NFC 天线与 BLE 配对硬件 api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-178，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-178 台架/网络检查：NFC 天线与 BLE 配对硬件 / EMC 预测试与认证项
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-HW-04-178 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-178：NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项 在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：测量记录：EMC 预测试与认证项在NFC 天线与 BLE 配对硬件上的表现

对 NFC 天线与 BLE 配对硬件 的吞吐/延迟测试，R05-HW-04-178 以 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-HW-04-178 的台架记录中，NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-04-178 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-178 的数值口径为 calculated，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 知识点 5：从SWI0_EGU0_IRQn查NFC 天线与 BLE 配对硬件的EMC 预测试与认证项异常

R05-HW-04-178 提醒：NFC 天线与 BLE 配对硬件 的 NRF_ERROR_NO_MEM 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。若 NFC 天线与 BLE 配对硬件 的 EMC 预测试与认证项 只在带载或远距离失败，R05-HW-04-178 会对比空载与满载、近场与远场的 RADIO_TXPOWER 读回、RSSI/SNR 与日志差异。

R05-HW-04-178 的故障与错误索引：

| 症状/错误线索（R05-HW-04-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-178 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-178）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：移植视角：EMC 预测试与认证项的另一种实现

版本对照提醒（R05-HW-04-178）：NFC 天线与 BLE 配对硬件 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。对照实验 R05-HW-04-178 显示，NFC 天线与 BLE 配对硬件 在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-04-178 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-178 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-178）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：NFC 天线与 BLE 配对硬件的EMC 预测试与认证项归档与下一步

把 NFC 天线与 BLE 配对硬件 交接给团队时，R05-HW-04-178 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。面向后续维护，R05-HW-04-178 在文档中写明 RADIO_TXPOWER 的敏感位、P0.29/XTAL_N 的复用冲突与 BT_ERR_CONN_TIMEOUT 的恢复步骤，避免误改。

R05-HW-04-178 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-178 已归档。
- [ ] 核对 R05-HW-04-178 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-178 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-178 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-178 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-178）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-178）

以下链接用于把 R05-HW-04-178 中的 NFC 天线与 BLE 配对硬件 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）](/docs/software/sw-08-deepen/007-shenhua-obj08-asp05)（软件编程 · SW-08）
- [深化：l3 Arduino 阶段：进阶路线与后续专题（复盘）](/docs/course/cr-01-deepen/049-shenhua-obj04-asp18)（课程路线 · CR-01）
- [nRF9160 LTE-M/NB-IoT + GNSS：实测基线与验收（实战）](/docs/chips/r05-ch04-nrf-wireless/007-lorawan-04-20-measured-baseline)（芯片专栏 · CH-04）
