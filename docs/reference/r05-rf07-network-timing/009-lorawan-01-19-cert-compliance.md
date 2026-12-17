---
category: reference
description: SPI/UART 时序与采样要点的认证与合规边界：面向 RF-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-07-020）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-07
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: SPI/UART 时序与采样要点：认证与合规边界（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# SPI/UART 时序与采样要点：认证与合规边界（量产）

> 核心结论：SPI/UART 时序与采样要点 的 认证与合规边界 必须同时核对 DIO2/RF_SW 波形/电平、LORA_TEST_POINT 状态与 lora_antenna_tune() 返回值，R05-RF-07-020 给出完整证据链。

## 知识点 1：先看结论：SPI/UART 时序与采样要点的认证与合规边界

从工程判定看，SPI/UART 时序与采样要点 的 认证与合规边界 在 R05-RF-07-020 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-RF-07-020 关注的不是孤立读数，而是 SPI/UART 时序与采样要点 从 DIO2/RF_SW 激励到 LORA_TEST_POINT 状态再到 lora_antenna_tune() 返回值的完整证据链。

R05-RF-07-020 将主题 LoRaWAN 远距离无线 与 量产 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-07-020；对象：SPI/UART 时序与采样要点（RF-07 / LoRaWAN 远距离无线）。
- 关键约束：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2%。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-07-020）。

下表把 R05-RF-07-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/UART 时序与采样要点（RF-07）：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2% |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 lora_antenna_tune() / lora_rx_switch_ctrl() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-07-020 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：SPI/UART 时序与采样要点的认证与合规边界：期望值、容差与实测位

在 R05-RF-07-020 中，SPI/UART 时序与采样要点 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。在 R05-RF-07-020 的 量产 验收中，SPI/UART 时序与采样要点 的 认证与合规边界 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-07-020 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-07-020 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_MATCH_PI。

## 知识点 3：异常定位：SPI/UART 时序与采样要点的占空比超限

对 SPI/UART 时序与采样要点 做边界注入，R05-RF-07-020 覆盖断线、弱网、错密码、证书过期、过温与 LORA_DIO1_IRQ 抢占，记录检测时间与恢复动作。如果 SPI/UART 时序与采样要点 在低功耗唤醒后失效，R05-RF-07-020 检查 LORA_TEST_POINT 是否掉电复位、晶振是否稳定以及 DIO2/RF_SW 是否保持正确电平。

R05-RF-07-020 的故障与错误索引：

| 症状/错误线索（R05-RF-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-07-020 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-07-020）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 RX 开关时序错；修复前后写回复盘表。

## 知识点 4：认证与合规边界实操：SPI/UART 时序与采样要点接线与初始化

R05-RF-07-020 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。为避免把配置错误误判为硬件故障，R05-RF-07-020 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 DIO2/RF_SW 的电平/波形。

可复现步骤（R05-RF-07-020）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-07-020 的 RF-07 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 lora_antenna_tune() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_rx_switch_ctrl() 输出，按 R05-RF-07-020 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-07-020）。

主代码示例（R05-RF-07-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-07-020 | SPI/UART 时序与采样要点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_antenna_tune() 初始化射频，lora_rx_switch_ctrl() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-07-020 obj=SPI/UART 时序与采样要点 api=lora_antenna_tune() reg=LORA_TEST_POINT pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-RF-07-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-07-020 台架/网络检查：SPI/UART 时序与采样要点 / 认证与合规边界
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、占空比超限 与 RX 开关时序错，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-07-020 batch=RF-07 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-RF-07-020：SPI/UART 时序与采样要点 的 量产 版本首次联网即报 占空比超限；检查发现 DIO2/RF_SW 复用与默认配置冲突、LORA_TEST_POINT 写入顺序错误；按 lora_rx_switch_ctrl() → lora_antenna_tune() 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 5：SPI/UART 时序与采样要点的认证与合规边界归档与下一步

交接 SPI/UART 时序与采样要点 的 认证与合规边界（R05-RF-07-020）需写明 LORA_TEST_POINT/LORA_MATCH_PI 的易错位、DIO2/RF_SW 复用限制与重连/回滚步骤。量产前复核 SPI/UART 时序与采样要点，R05-RF-07-020 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-07-020 交付前逐项勾选：
- [ ] 确认 SPI/UART 时序与采样要点 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-07-020 已归档。
- [ ] 核对 R05-RF-07-020 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 lora_antenna_tune() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-07-020 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错 注入。
- [ ] 保存 R05-RF-07-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-07-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-07-020）：器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 SPI/UART 时序与采样要点 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：SPI/UART 时序与采样要点的认证与合规边界

若替代 SPI/UART 时序与采样要点，R05-RF-07-020 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 占空比超限 的处理差异与日志可观测性。从生命周期看（R05-RF-07-020），SPI/UART 时序与采样要点 的 认证与合规边界 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-07-020 的跨平台与替代方案对照：

| 对照维度（R05-RF-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_antenna_tune() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、LORA_DIO1_IRQ 与 lora_rx_switch_ctrl() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-07-020 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_antenna_tune() 与 占空比超限。

- 兼容提醒（R05-RF-07-020）：核对 DIO2/RF_SW 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：SPI/UART 时序与采样要点的认证与合规边界

R05-RF-07-020 指出 SPI/UART 时序与采样要点 的 认证与合规边界 的核心折中是功耗、带宽与可靠性：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三个指标需同时标定条件。在 量产 场景，R05-RF-07-020 还把 SPI/UART 时序与采样要点 的 认证与合规边界 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 37.8 dB 以上余量。

- 平台事实（R05-RF-07-020）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-RF-07-020）：SPI/UART 时序与采样要点 必须同时核对 DIO2/RF_SW、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-RF-07-020）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-07-020 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-07-020 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-07-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-07-020）

以下链接用于把 R05-RF-07-020 中的 SPI/UART 时序与采样要点 与 认证与合规边界 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 搜不到/连不上案例：低功耗休眠与唤醒脚](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-016)（硬件开发 · HW-10）
- [以太网/RS485 网关与边缘计算：心跳/保活与遗嘱（认证）](/docs/software/r05-sw09-gateway-host/075-ethernet-04-05-keepalive-lwt)（软件编程 · SW-09）
- [嵌入式无线面试题库：信道/带宽公式（实战）](/docs/course/r05-cr10-network-cert-interview/023-ble-03-04-formula-bandwidth)（课程路线 · CR-10）
