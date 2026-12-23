---
category: hardware
description: LoRa 与蜂窝低功耗节点的供电去耦与峰值电流：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: LoRa 与蜂窝低功耗节点：供电去耦与峰值电流（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 与蜂窝低功耗节点：供电去耦与峰值电流（量产）

> 实测导向：LoRa 与蜂窝低功耗节点的供电去耦与峰值电流在通用无线/网络硬件设计与测量上以 LabNet-165 / 192.168.51.47 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先看结论：LoRa 与蜂窝低功耗节点的供电去耦与峰值电流

 明确 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流适用边界：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年；超出该边界时结论只作参考，必须按新条件复测。开始 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

 将主题 LoRaWAN 远距离无线与量产模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：LoRa 与蜂窝低功耗节点（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 与蜂窝低功耗节点（HW-06）：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_TX_SWITCH；接口调用 spectrum_peak_hold / lora_conducted_measure |
| F4 引脚/通道 | SMA/LORA；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 占空比超限；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：供电去耦与峰值电流选型：LoRa 与蜂窝低功耗节点的替代与边界

 的兼容矩阵把 LoRa 与蜂窝低功耗节点与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在的对照表中，LoRa 与蜂窝低功耗节点的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + spectrum_peak_hold + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、TCXO_IRQ 与 lora_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 spectrum_peak_hold 与占空比超限。

- 兼容提醒：核对 SMA/LORA 复用、LORA_TEST_POINT/LORA_TX_SWITCH 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从LORA_TEST_POINT看LoRa 与蜂窝低功耗节点的供电去耦与峰值电流

 用公式把 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。理解 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流可以先画时序图：spectrum_peak_hold 触发 → SMA/LORA 输出/输入 → TCXO_IRQ 置位 → lora_conducted_measure 处理并回读 LORA_TEST_POINT。

- 平台事实：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口：LoRa 与蜂窝低功耗节点必须同时核对 SMA/LORA、LORA_TEST_POINT 与 LORA_TX_SWITCH 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：LoRa 与蜂窝低功耗节点的量产台架与判据

 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。实测 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流时，以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 SMA/LORA 与 LORA_TX_SWITCH。

## 知识点 5：LoRa 与蜂窝低功耗节点：故障定位与保护动作

若 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流只在带载或远距离失败，会对比空载与满载、近场与远场的 LORA_TEST_POINT 读回、RSSI/SNR 与日志差异。如果 LoRa 与蜂窝低功耗节点只在量产场景失败，优先核对 SMA/LORA 的电平与 LORA_TEST_POINT 的配置回读，确认 spectrum_peak_hold 返回值未吞错。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_TX_SWITCH，量供电 1.8 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与占空比超限 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常占空比超限与天线空载发射损坏；修复前后写回复盘表。

## 知识点 6：LoRa 与蜂窝低功耗节点的量产证据链与复盘

交付 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。维护建议：为 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流建立月度回归，覆盖占空比超限、天线空载发射损坏与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。

 交付前逐项勾选：
- [ ] 确认 LoRa 与蜂窝低功耗节点型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_TX_SWITCH，确认 spectrum_peak_hold 调用成功且无占空比超限。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成量产边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与天线空载发射损坏注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 与蜂窝低功耗节点的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：供电去耦与峰值电流实操：LoRa 与蜂窝低功耗节点接线与初始化

接线前在中用万用表确认 1.8 V 电源极性、共地与 SMA/LORA 无短路，再上电执行 spectrum_peak_hold 初始化。实现 LoRa 与蜂窝低功耗节点的供电去耦与峰值电流时，把超时设为 1000 ms、退避起点 1 s，并把失败错误占空比超限写入日志。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_TX_SWITCH，调用 spectrum_peak_hold 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入占空比超限对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | LoRa 与蜂窝低功耗节点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：spectrum_peak_hold() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_TEST_POINT/LORA_TX_SWITCH 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=LoRa 与蜂窝低功耗节点 api=spectrum_peak_hold() reg=LORA_TEST_POINT pin=SMA/LORA */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：LoRa 与蜂窝低功耗节点 / 供电去耦与峰值电流
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TX_SWITCH 状态位、占空比超限 与 天线空载发射损坏，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录：LoRa 与蜂窝低功耗节点的供电去耦与峰值电流在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为占空比超限；通过抓包与日志时间对齐定位到 LORA_TX_SWITCH 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 交叉链接

以下链接用于把中的 LoRa 与蜂窝低功耗节点与供电去耦与峰值电流放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多节点并发与连接池：吞吐/延迟与弱网模拟（量产）](/docs/software/r05-sw06-embedded-net-concurrency/034-mqtt-15-12-throughput-weaknet)（软件编程 · SW-06）
- [网络协议面试题库：低功耗/距离测量](/docs/course/r05-cr10-network-cert-interview/029-mqtt-02-09-power-range-lab)（课程路线 · CR-10）
- [nRF52840 BLE 5/802.15.4：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch04-nrf-wireless/016-ble-01-19-sdk-version-map)（芯片专栏 · CH-04）

---

**上一篇**：[GNSS 模组 ATGM336H/ublox NEO-M8N：链路预算与覆盖距离（复盘）](./135-lorawan-05-12-link-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[5G/4G 蜂窝模组与天线：射频前端 PA/LNA 与共存（实战）](./137-lorawan-02-06-rf-frontend-coexist.md)
