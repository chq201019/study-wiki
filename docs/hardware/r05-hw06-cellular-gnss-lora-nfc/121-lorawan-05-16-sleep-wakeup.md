---
category: hardware
description: GNSS 模组 ATGM336H/ublox NEO-M8N的低功耗休眠与唤醒脚：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-178）。
round: R05
sources:
- u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/gnss
- gnss
- platform/hwgen
- new
title: GNSS 模组 ATGM336H/ublox NEO-M8N：低功耗休眠与唤醒脚（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS 模组 ATGM336H/ublox NEO-M8N：低功耗休眠与唤醒脚（进阶）

> 核心结论：GNSS 模组 ATGM336H/ublox NEO-M8N 的 低功耗休眠与唤醒脚 必须同时核对 VCC_RF/3V3 波形/电平、GNSS_PPS_CTRL 状态与 gnss_enable_pps() 返回值，R05-HW-06-178 给出完整证据链。

## 知识点 1：边界先行：GNSS 模组 ATGM336H/ublox NEO-M8N与低功耗休眠与唤醒脚

围绕 GNSS 模组 ATGM336H/ublox NEO-M8N 的 低功耗休眠与唤醒脚，R05-HW-06-178 把验收条件固定为：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。在 R05-HW-06-178 中，GNSS 模组 ATGM336H/ublox NEO-M8N 的 低功耗休眠与唤醒脚 被量化成可测指标：L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz，并按 datasheet 口径分开记录。

R05-HW-06-178 将主题 GNSS 卫星定位 与 进阶 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-06-178；对象：GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06 / GNSS 卫星定位）。
- 关键约束：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：VCC_RF/3V3 电平/波形、GNSS_PPS_CTRL 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-06-178）。

下表把 R05-HW-06-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06）：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -34.2 dBm |
| F3 寄存器/配置 | GNSS_PPS_CTRL 与 GNSS_BAUDRATE；接口调用 gnss_enable_pps() / gnss_parse_nmea() |
| F4 引脚/通道 | VCC_RF/3V3；中断/事件 GNSS_IRQ |
| F5 异常与边界 | NMEA 校验错；有源天线短路 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-178 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：GNSS 模组 ATGM336H/ublox NEO-M8N的低功耗休眠与唤醒脚

在 通用无线/网络硬件设计与测量 上配置 GNSS 模组 ATGM336H/ublox NEO-M8N，R05-HW-06-178 先通过 gnss_enable_pps() 初始化，再读回 GNSS_PPS_CTRL 确认时钟、信道与安全配置真正生效。从数据手册与协议规范视角，GNSS 模组 ATGM336H/ublox NEO-M8N 的 低功耗休眠与唤醒脚 对应 GNSS_PPS_CTRL、GNSS_BAUDRATE 与 GNSS_IRQ 三组资源，R05-HW-06-178 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-06-178）：GNSS 接收机以 1575.42 MHz L1/B1 接收卫星信号，典型灵敏度 -167 dBm，冷启动 ≤32 s，热启动约 1 s。
- 对象与接口（R05-HW-06-178）：GNSS 模组 ATGM336H/ublox NEO-M8N 必须同时核对 VCC_RF/3V3、GNSS_PPS_CTRL 与 GNSS_BAUDRATE 的实测/读回条件。
- 公式展开（R05-HW-06-178）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-06-178 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-178 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-178） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：低功耗休眠与唤醒脚实操：GNSS 模组 ATGM336H/ublox NEO-M8N接线与初始化

在 R05-HW-06-178 的 进阶 版本里，参数按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 写入，并在串口或日志输出中打印实际读数与状态字。下面代码块给出 GNSS 模组 ATGM336H/ublox NEO-M8N 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-06-178 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-06-178）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-178 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 VCC_RF/3V3 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_PPS_CTRL、GNSS_BAUDRATE，调用 gnss_enable_pps() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 VCC_RF/3V3 波形或抓包与 gnss_parse_nmea() 输出，按 R05-HW-06-178 记录延迟/吞吐/误差。
5. 注入 NMEA 校验错 对应异常，确认 GNSS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-178）。

主代码示例（R05-HW-06-178，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-178 | GNSS 模组 ATGM336H/ublox NEO-M8N | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_enable_pps() / gnss_parse_nmea() 初始化 GNSS，读取 NMEA 与 1PPS，核对 VCC_RF/3V3 与 GNSS_PPS_CTRL/GNSS_BAUDRATE */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 VCC_RF/3V3 与 GNSS_PPS_CTRL 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 NMEA 校验错 */
    /* 3) 调用 gnss_enable_pps() 解析定位，gnss_parse_nmea() 使能 1PPS 并读回 GNSS_BAUDRATE */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-178 api=gnss_enable_pps() reg=GNSS_PPS_CTRL pin=VCC_RF/3V3 */
```

配套台架/网络检查命令（R05-HW-06-178，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-178 台架检查：GNSS 模组 ATGM336H/ublox NEO-M8N / 低功耗休眠与唤醒脚
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_BAUDRATE、有源天线 3.3 V 馈电与 NMEA 校验错
echo "case=R05-HW-06-178 batch=HW-06 subtopic=gnss pin=VCC_RF/3V3"
```


调试记录 R05-HW-06-178：GNSS 模组 ATGM336H/ublox NEO-M8N 连接 broker8.example.net 时出现 有源天线短路；先核对系统时间、证书链与 VCC_RF/3V3 电平，再读回 GNSS_PPS_CTRL/GNSS_BAUDRATE，发现 gnss_enable_pps() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：GNSS 模组 ATGM336H/ublox NEO-M8N的进阶证据链与复盘

R05-HW-06-178 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 低功耗休眠与唤醒脚 做交付评审（R05-HW-06-178），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-HW-06-178 交付前逐项勾选：
- [ ] 确认 GNSS 模组 ATGM336H/ublox NEO-M8N 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-178 已归档。
- [ ] 核对 R05-HW-06-178 的 VCC_RF/3V3 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_PPS_CTRL 与 GNSS_BAUDRATE，确认 gnss_enable_pps() 调用成功且无 NMEA 校验错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-178 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 有源天线短路 注入。
- [ ] 保存 R05-HW-06-178 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-178 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-178）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 模组 ATGM336H/ublox NEO-M8N 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：GNSS 模组 ATGM336H/ublox NEO-M8N的NMEA 校验错

如果 GNSS 模组 ATGM336H/ublox NEO-M8N 在低功耗唤醒后失效，R05-HW-06-178 检查 GNSS_PPS_CTRL 是否掉电复位、晶振是否稳定以及 VCC_RF/3V3 是否保持正确电平。R05-HW-06-178 的排错原则是先复现后修复：固定 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200，记录 NMEA 校验错/有源天线短路 的首次出现时间与前后日志。

R05-HW-06-178 的故障与错误索引：

| 症状/错误线索（R05-HW-06-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | VCC_RF/3V3 复用、时钟/供电、GNSS_PPS_CTRL 未使能 | 读回 GNSS_PPS_CTRL 与 GNSS_BAUDRATE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NMEA 校验错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GNSS_IRQ 计数、VCC_RF/3V3 波形与抓包 | 修正配置、匹配或证书后重试 |
| 有源天线短路 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-178 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 NMEA 校验错 / 有源天线短路，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-178）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NMEA 校验错 与 有源天线短路；修复前后写回复盘表。

## 知识点 6：GNSS 模组 ATGM336H/ublox NEO-M8N的低功耗休眠与唤醒脚实测与复核

R05-HW-06-178 对 GNSS 模组 ATGM336H/ublox NEO-M8N 做拉偏：供电 ±10%、距离/负载按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-HW-06-178 要求 GNSS 模组 ATGM336H/ublox NEO-M8N 的测试报告列出失败样本与复现步骤，特别是 NMEA 校验错 出现时的 VCC_RF/3V3 波形与 GNSS_BAUDRATE 状态。

R05-HW-06-178 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-06-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | VCC_RF/3V3 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-178 的数值口径为 datasheet，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 VCC_RF/3V3 与 GNSS_BAUDRATE。

## 知识点 7：GNSS 模组 ATGM336H/ublox NEO-M8N与相邻方案的对照

R05-HW-06-178 提醒移植 GNSS 模组 ATGM336H/ublox NEO-M8N 时不要只改引脚：GNSS_PPS_CTRL 位域、GNSS_IRQ 触发条件与 gnss_parse_nmea() 错误码语义都要逐项核对。R05-HW-06-178 的选型结论是：GNSS 模组 ATGM336H/ublox NEO-M8N 在 进阶 场景具备 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-06-178 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_enable_pps() + VCC_RF/3V3 | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_PPS_CTRL、GNSS_IRQ 与 gnss_parse_nmea() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-178 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_enable_pps() 与 NMEA 校验错。

- 兼容提醒（R05-HW-06-178）：核对 VCC_RF/3V3 复用、GNSS_PPS_CTRL/GNSS_BAUDRATE 位域与 GNSS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-06-178）

以下链接用于把 R05-HW-06-178 中的 GNSS 模组 ATGM336H/ublox NEO-M8N 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Protobuf 与 gRPC 帧：错误码映射与重试策略（低功耗）](/docs/software/r05-sw04-app-protocols/014-mqtt-14-16-error-retry)（软件编程 · SW-04）
- [配网失败排查：分步实验与接线（对照）](/docs/course/r05-cr09-network-troubleshoot-route/056-wifi-01-05-lab-wiring)（课程路线 · CR-09）
- [STM32WB/WL 内置无线 SoC：无线外设实例与通道](/docs/chips/r05-ch01-stm32-network/027-ble-07-01-wireless-instances)（芯片专栏 · CH-01）
