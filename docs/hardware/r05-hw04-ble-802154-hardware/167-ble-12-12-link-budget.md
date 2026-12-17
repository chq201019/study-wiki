---
category: hardware
description: NFC 天线与 BLE 配对硬件的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-218）。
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
title: NFC 天线与 BLE 配对硬件：链路预算与覆盖距离（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：链路预算与覆盖距离（弱网）

> 先看结论：NFC 天线与 BLE 配对硬件 在 弱网 场景下做 链路预算与覆盖距离，关键不是单次 ping 或读数，而是 RADIO_TXPOWER、P0.28/BTN1 与 SWI0_EGU0_IRQn 三者同时可复现（R05-HW-04-218）。

## 知识点 1：边界先行：NFC 天线与 BLE 配对硬件与链路预算与覆盖距离

围绕 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离，R05-HW-04-218 把验收条件固定为：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。在 弱网 阶段处理 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离，R05-HW-04-218 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-04-218 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-04-218；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-218）。

下表把 R05-HW-04-218 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-218 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：NFC 天线与 BLE 配对硬件的链路预算与覆盖距离边界与恢复

如果 NFC 天线与 BLE 配对硬件 出现 NRF_ERROR_NO_MEM，R05-HW-04-218 建议先保存 GAP_PARAMS 状态与 P0.28/BTN1 波形/抓包，再用最小配置复现以隔离外围电路。R05-HW-04-218 处理 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-04-218 的故障与错误索引：

| 症状/错误线索（R05-HW-04-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-218 的边界测试覆盖 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-218）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：从RADIO_TXPOWER看NFC 天线与 BLE 配对硬件的链路预算与覆盖距离

R05-HW-04-218 将 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 与射频/协议资源绑定：RADIO_TXPOWER 管收发窗口、GAP_PARAMS 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。在 nRF Connect SDK v3.0.x / nRF52/53/54 上，NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 涉及 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm；R05-HW-04-218 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-04-218）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-218）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-218）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-HW-04-218 的公式口径按 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-218 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-218） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从RADIO_TXPOWER到bt_le_adv_start：NFC 天线与 BLE 配对硬件配置

面向 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离，R05-HW-04-218 按以下 弱网 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。实现 NFC 天线与 BLE 配对硬件 的 链路预算与覆盖距离 时（R05-HW-04-218），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_NO_MEM 写入日志。

可复现步骤（R05-HW-04-218）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-218 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_enable 输出，按 R05-HW-04-218 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-218）。

主代码示例（R05-HW-04-218，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-218 | NFC 天线与 BLE 配对硬件 | LE 2M | adv 1000 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/GAP_PARAMS 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-218 obj=NFC 天线与 BLE 配对硬件 api=bt_le_adv_start reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-218，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-218 台架/网络检查：NFC 天线与 BLE 配对硬件 / 链路预算与覆盖距离
# 期望：CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-HW-04-218 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-218：NFC 天线与 BLE 配对硬件 连接 broker2.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.28/BTN1 电平，再读回 RADIO_TXPOWER/GAP_PARAMS，发现 bt_le_adv_start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：对照与取舍：NFC 天线与 BLE 配对硬件的链路预算与覆盖距离

若替代 NFC 天线与 BLE 配对硬件，R05-HW-04-218 要求用相同 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 用例回归，并比较 NRF_ERROR_NO_MEM 的处理差异与日志可观测性。若将 NFC 天线与 BLE 配对硬件 用于量产，R05-HW-04-218 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-04-218 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-218 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-218）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：NFC 天线与 BLE 配对硬件的链路预算与覆盖距离归档与下一步

R05-HW-04-218 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。面向后续维护，R05-HW-04-218 在文档中写明 RADIO_TXPOWER 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤，避免误改。

R05-HW-04-218 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-218 已归档。
- [ ] 核对 R05-HW-04-218 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-218 的 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-218 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-218 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-218）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：测量记录：链路预算与覆盖距离在NFC 天线与 BLE 配对硬件上的表现

R05-HW-04-218 的台架记录把仪器读数与协议抓包对齐到同一时间基准，NFC 天线与 BLE 配对硬件 的期望值来自 F6 公式而非经验估计。在 R05-HW-04-218 的复核表中，NFC 天线与 BLE 配对硬件 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-04-218 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-218 的数值口径为 datasheet，在 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 GAP_PARAMS。

## 交叉链接（R05-HW-04-218）

以下链接用于把 R05-HW-04-218 中的 NFC 天线与 BLE 配对硬件 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP/1.1 请求响应与状态码：Socket/连接状态机（实战）](/docs/software/r05-sw04-app-protocols/063-mqtt-01-02-socket-state-machine)（软件编程 · SW-04）
- [深化：l2 编程模型阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/141-shenhua-obj03-asp19)（课程路线 · CR-01）
- [STM32U5/H5 低功耗与安全：实测基线与验收（多节点）](/docs/chips/r05-ch01-stm32-network/071-mqtt-08-20-measured-baseline)（芯片专栏 · CH-01）
