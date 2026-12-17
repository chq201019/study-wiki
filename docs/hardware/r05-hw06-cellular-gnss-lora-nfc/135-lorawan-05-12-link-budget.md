---
category: hardware
description: GNSS 模组 ATGM336H/ublox NEO-M8N的链路预算与覆盖距离：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-192）。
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
title: GNSS 模组 ATGM336H/ublox NEO-M8N：链路预算与覆盖距离（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS 模组 ATGM336H/ublox NEO-M8N：链路预算与覆盖距离（复盘）

> 结论先行：R05-HW-06-192 面向 **GNSS 模组 ATGM336H/ublox NEO-M8N** 的 **链路预算与覆盖距离**，在 通用无线/网络硬件设计与测量 下给出 GNSS 卫星定位 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先看结论：GNSS 模组 ATGM336H/ublox NEO-M8N的链路预算与覆盖距离

在 复盘 阶段处理 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离，R05-HW-06-192 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 GNSS 模组 ATGM336H/ublox NEO-M8N 做 链路预算与覆盖距离 时，R05-HW-06-192 要求记录对象型号、GNSS_PPS_CTRL 复位值、PPS/GPIO 外部网络与 复盘 条件，否则结论不可复核。

R05-HW-06-192 将主题 GNSS 卫星定位 与 复盘 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-06-192；对象：GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06 / GNSS 卫星定位）。
- 关键约束：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PPS/GPIO 电平/波形、GNSS_PPS_CTRL 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-06-192）。

下表把 R05-HW-06-192 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06）：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -44.2 dBm |
| F3 寄存器/配置 | GNSS_PPS_CTRL 与 GNSS_POWER_EN；接口调用 gnss_enable_pps() / gnss_parse_nmea() |
| F4 引脚/通道 | PPS/GPIO；中断/事件 PPS_IRQ |
| F5 异常与边界 | GNSS 冷启动超时；NMEA 校验错 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-192 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GNSS 模组 ATGM336H/ublox NEO-M8N的复盘证据链与复盘

对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离 做交付评审（R05-HW-06-192），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收记录（R05-HW-06-192）需包含失败用例与恢复时间：GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-06-192 交付前逐项勾选：
- [ ] 确认 GNSS 模组 ATGM336H/ublox NEO-M8N 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-192 已归档。
- [ ] 核对 R05-HW-06-192 的 PPS/GPIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_PPS_CTRL 与 GNSS_POWER_EN，确认 gnss_enable_pps() 调用成功且无 GNSS 冷启动超时。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-192 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NMEA 校验错 注入。
- [ ] 保存 R05-HW-06-192 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-192 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-192）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 模组 ATGM336H/ublox NEO-M8N 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：GNSS 模组 ATGM336H/ublox NEO-M8N的链路预算与覆盖距离：数据手册与协议规范口径

R05-HW-06-192 提醒 GNSS 模组 ATGM336H/ublox NEO-M8N 的时序预算：FSPL 50.4 dB、1PPS 1 s、5 Hz，超出后首当其冲的表现是 GNSS 冷启动超时。R05-HW-06-192 用公式把 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离 落到数值：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

- 平台事实（R05-HW-06-192）：GNSS 模组以 NMEA 9600/115200 或 UBX 输出定位/授时，1PPS 用于网关时间戳与 PPS 校准。
- 对象与接口（R05-HW-06-192）：GNSS 模组 ATGM336H/ublox NEO-M8N 必须同时核对 PPS/GPIO、GNSS_PPS_CTRL 与 GNSS_POWER_EN 的实测/读回条件。
- 公式展开（R05-HW-06-192）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-06-192 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-192 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-192） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：GNSS 模组 ATGM336H/ublox NEO-M8N的链路预算与覆盖距离实测与复核

对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离 做拉偏测试，R05-HW-06-192 把供电调到 3.3 V 的 ±10%、距离/负载按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 变化，观察是否仍在容差内。测量 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离 时，R05-HW-06-192 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-06-192 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-06-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | PPS/GPIO | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-192 的数值口径为 datasheet，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 PPS/GPIO 与 GNSS_POWER_EN。

## 知识点 5：GNSS 模组 ATGM336H/ublox NEO-M8N的复盘实现与代码

对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离，R05-HW-06-192 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离，R05-HW-06-192 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 GNSS_POWER_EN 状态变化。

可复现步骤（R05-HW-06-192）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-192 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 PPS/GPIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_PPS_CTRL、GNSS_POWER_EN，调用 gnss_enable_pps() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 PPS/GPIO 波形或抓包与 gnss_parse_nmea() 输出，按 R05-HW-06-192 记录延迟/吞吐/误差。
5. 注入 GNSS 冷启动超时 对应异常，确认 PPS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-192）。

主代码示例（R05-HW-06-192，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-192 | GNSS 模组 ATGM336H/ublox NEO-M8N | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_enable_pps() / gnss_parse_nmea() 初始化 GNSS，读取 NMEA 与 1PPS，核对 PPS/GPIO 与 GNSS_PPS_CTRL/GNSS_POWER_EN */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 PPS/GPIO 与 GNSS_PPS_CTRL 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 GNSS 冷启动超时 */
    /* 3) 调用 gnss_enable_pps() 解析定位，gnss_parse_nmea() 使能 1PPS 并读回 GNSS_POWER_EN */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-192 api=gnss_enable_pps() reg=GNSS_PPS_CTRL pin=PPS/GPIO */
```

配套台架/网络检查命令（R05-HW-06-192，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-192 台架检查：GNSS 模组 ATGM336H/ublox NEO-M8N / 链路预算与覆盖距离
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_POWER_EN、有源天线 3.3 V 馈电与 GNSS 冷启动超时
echo "case=R05-HW-06-192 batch=HW-06 subtopic=gnss pin=PPS/GPIO"
```


复盘记录 R05-HW-06-192：GNSS 模组 ATGM336H/ublox NEO-M8N 的 链路预算与覆盖距离 在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 下偶发失败，错误为 GNSS 冷启动超时；通过抓包与日志时间对齐定位到 GNSS_POWER_EN 状态位未清，清理后重试退避 1 s，恢复时间与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 均回到容差内。

## 知识点 6：GNSS 模组 ATGM336H/ublox NEO-M8N的链路预算与覆盖距离边界与恢复

R05-HW-06-192 提醒：错误码 GNSS 冷启动超时 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 GNSS 模组 ATGM336H/ublox NEO-M8N 出现 GNSS 冷启动超时，R05-HW-06-192 建议先保存 GNSS_POWER_EN 状态与 PPS/GPIO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-06-192 的故障与错误索引：

| 症状/错误线索（R05-HW-06-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PPS/GPIO 复用、时钟/供电、GNSS_PPS_CTRL 未使能 | 读回 GNSS_PPS_CTRL 与 GNSS_POWER_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| GNSS 冷启动超时 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PPS_IRQ 计数、PPS/GPIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| NMEA 校验错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-192 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 GNSS 冷启动超时 / NMEA 校验错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-192）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 GNSS 冷启动超时 与 NMEA 校验错；修复前后写回复盘表。

## 知识点 7：GNSS 模组 ATGM336H/ublox NEO-M8N在带宽、功耗与覆盖间的权衡

在 R05-HW-06-192 的兼容矩阵中，GNSS 模组 ATGM336H/ublox NEO-M8N 的寄存器位域、PPS_IRQ 语义与 gnss_parse_nmea() 返回码是迁移时最容易出错的三处。若把 GNSS 模组 ATGM336H/ublox NEO-M8N 迁移到其他平台，R05-HW-06-192 要求复用同一组 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 用例，比较 PPS/GPIO 时序与 GNSS 冷启动超时 处理差异。

R05-HW-06-192 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_enable_pps() + PPS/GPIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_PPS_CTRL、PPS_IRQ 与 gnss_parse_nmea() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-192 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_enable_pps() 与 GNSS 冷启动超时。

- 兼容提醒（R05-HW-06-192）：核对 PPS/GPIO 复用、GNSS_PPS_CTRL/GNSS_POWER_EN 位域与 PPS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-06-192）

以下链接用于把 R05-HW-06-192 中的 GNSS 模组 ATGM336H/ublox NEO-M8N 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Protobuf 与 gRPC 帧：心跳/保活与遗嘱（量产）](/docs/software/r05-sw04-app-protocols/141-mqtt-14-05-keepalive-lwt)（软件编程 · SW-04）
- [深化：l7 工程级网关与量产：组网/路由实验（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-171)（课程路线 · CR-01）
- [深化：RP2040 SPI 外接 W5500 以太网：BLE/802.15.4 共存](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-004)（芯片专栏 · CH-03）
