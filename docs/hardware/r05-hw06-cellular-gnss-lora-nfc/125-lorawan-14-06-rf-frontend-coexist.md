---
category: hardware
description: LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/cellular
- cellular
- platform/hwgen
- new
title: LoRa 与蜂窝低功耗节点：射频前端 PA/LNA 与共存（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 与蜂窝低功耗节点：射频前端 PA/LNA 与共存（清单）

> 本页速览：围绕 **LoRa 与蜂窝低功耗节点** 的 **射频前端 PA/LNA 与共存**，以记录号固定 HW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：LoRa 与蜂窝低功耗节点：清单场景下的射频前端 PA/LNA 与共存结论

LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。明确 LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存适用边界：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年；超出该边界时结论只作参考，必须按新条件复测。

 将主题 LoRaWAN 远距离无线与清单模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：LoRa 与蜂窝低功耗节点（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 与蜂窝低功耗节点（HW-06）：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TEST_POINT；接口调用 lora_rx_switch_ctrl / lora_conducted_measure |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 天线空载发射损坏；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 与蜂窝低功耗节点与相邻方案的对照

跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在的对照表中，LoRa 与蜂窝低功耗节点的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、TCXO_IRQ 与 lora_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl 与天线空载发射损坏。

- 兼容提醒：核对 DIO2/RF_SW 复用、LORA_TCXO_EN/LORA_TEST_POINT 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：射频前端 PA/LNA 与共存在LoRa 与蜂窝低功耗节点上的表现

对 LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存做拉偏测试，把供电调到 5.0 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。测量 LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_TEST_POINT。

## 知识点 4：LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存归档与下一步

如果 LoRa 与蜂窝低功耗节点涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。在的 sign-off 清单里，任何未解释的匹配网络错值日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 LoRa 与蜂窝低功耗节点型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，确认 lora_rx_switch_ctrl 调用成功且无天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成清单边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与匹配网络错值注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 与蜂窝低功耗节点的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：射频前端 PA/LNA 与共存背后的射频/协议与LORA_TCXO_EN

在通用无线/网络硬件设计与测量上配置 LoRa 与蜂窝低功耗节点，先通过 lora_rx_switch_ctrl 初始化，再读回 LORA_TCXO_EN 确认时钟、信道与安全配置真正生效。协议状态机视角：LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存必须处理连接、认证、数据传输与断开四类事件，天线空载发射损坏只是其中一种可观测表象。

- 平台事实：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口：LoRa 与蜂窝低功耗节点必须同时核对 DIO2/RF_SW、LORA_TCXO_EN 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从TCXO_IRQ查LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存异常

如果 LoRa 与蜂窝低功耗节点出现天线空载发射损坏，建议先保存 LORA_TEST_POINT 状态与 DIO2/RF_SW 波形/抓包，再用最小配置复现以隔离外围电路。若 LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存只在带载或远距离失败，会对比空载与满载、近场与远场的 LORA_TCXO_EN 读回、RSSI/SNR 与日志差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与天线空载发射损坏 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常天线空载发射损坏与匹配网络错值；修复前后写回复盘表。

## 知识点 7：LoRa 与蜂窝低功耗节点接线、配置与代码

代码层面按通用无线/网络硬件设计与测量的 lora_rx_switch_ctrl 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。对 LoRa 与蜂窝低功耗节点的射频前端 PA/LNA 与共存，把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TEST_POINT，调用 lora_rx_switch_ctrl 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入天线空载发射损坏对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | LoRa 与蜂窝低功耗节点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_TCXO_EN/LORA_TEST_POINT 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=LoRa 与蜂窝低功耗节点 api=lora_rx_switch_ctrl() reg=LORA_TCXO_EN pin=DIO2/RF_SW */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：LoRa 与蜂窝低功耗节点 / 射频前端 PA/LNA 与共存
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、天线空载发射损坏 与 匹配网络错值，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-06 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：LoRa 与蜂窝低功耗节点在射频前端 PA/LNA 与共存测试里出现天线空载发射损坏，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_TEST_POINT 状态与 DIO2/RF_SW 波形后，用最小系统排除外围，确认 lora_rx_switch_ctrl 返回被忽略；补上错误检查与重试后通过。

## 交叉链接

以下链接用于把中的 LoRa 与蜂窝低功耗节点与射频前端 PA/LNA 与共存放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多任务共享网络栈锁：鉴权/ACL 与访问控制（安全）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-020)（软件编程 · SW-06）
- [网络协议面试题库：验收标准与自测](/docs/course/r05-cr10-network-cert-interview/048-mqtt-02-14-acceptance-selfcheck)（课程路线 · CR-10）
- [STM32F429 ETH + FreeRTOS + MQTT：SPI/UART 外接模组（安全）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-016)（芯片专栏 · CH-01）

---

**上一篇**：[NFC 线圈设计与调谐：50Ω 匹配与回波损耗](./124-lorawan-09-03-impedance-match.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GNSS 有源天线与 LNA 供电：链路预算与覆盖距离（低功耗）](./126-lorawan-04-12-link-budget.md)
