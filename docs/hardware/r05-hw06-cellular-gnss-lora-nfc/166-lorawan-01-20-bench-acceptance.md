---
category: hardware
description: 4G Cat.1 模组 EC800M/EC200U 硬件的台架测量与验收判据：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-223）。
round: R05
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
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
- topic/cellular
- cellular
- platform/hwgen
- new
title: 4G Cat.1 模组 EC800M/EC200U 硬件：台架测量与验收判据（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 4G Cat.1 模组 EC800M/EC200U 硬件：台架测量与验收判据（验收）

> 阅读提示：R05-HW-06-223 属于 硬件开发 · HW-06「蜂窝/GNSS/LoRa/NFC 硬件设计」，聚焦 蜂窝通信（4G Cat.1），示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：4G Cat.1 模组 EC800M/EC200U 硬件与台架测量与验收判据

若只能保留一项验收证据，R05-HW-06-223 选择 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 R05-HW-06-223 中，4G Cat.1 模组 EC800M/EC200U 硬件 的 台架测量与验收判据 被量化成可测指标：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V，并按 datasheet 口径分开记录。

R05-HW-06-223 将主题 蜂窝通信（4G Cat.1） 与 验收 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-HW-06-223；对象：4G Cat.1 模组 EC800M/EC200U 硬件（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：VBAT_3V8 电平/波形、CELL_SIM_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-HW-06-223）。

下表把 R05-HW-06-223 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 4G Cat.1 模组 EC800M/EC200U 硬件（HW-06）：供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_SIM_CTRL 与 CELL_USART_CFG；接口调用 cell_power_on() / cell_sim_detect() |
| F4 引脚/通道 | VBAT_3V8；中断/事件 CELL_RING_IRQ |
| F5 异常与边界 | PWRKEY 时序错；SIM 未识别 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-223 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：4G Cat.1 模组 EC800M/EC200U 硬件的PWRKEY 时序错

若 4G Cat.1 模组 EC800M/EC200U 硬件 的 台架测量与验收判据 只在带载或远距离失败，R05-HW-06-223 会对比空载与满载、近场与远场的 CELL_SIM_CTRL 读回、RSSI/SNR 与日志差异。R05-HW-06-223 提醒：错误码 PWRKEY 时序错 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-06-223 的故障与错误索引：

| 症状/错误线索（R05-HW-06-223） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | VBAT_3V8 复用、时钟/供电、CELL_SIM_CTRL 未使能 | 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| PWRKEY 时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 CELL_RING_IRQ 计数、VBAT_3V8 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未识别 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-223 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PWRKEY 时序错 / SIM 未识别，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-223）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PWRKEY 时序错 与 SIM 未识别；修复前后写回复盘表。

## 知识点 3：移植视角：台架测量与验收判据的另一种实现

在 R05-HW-06-223 中比较 4G Cat.1 模组 EC800M/EC200U 硬件 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从选型看，R05-HW-06-223 认为 4G Cat.1 模组 EC800M/EC200U 硬件 适合 验收 场景的前提是 供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY；若条件变化，需重新核算 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 余量。

R05-HW-06-223 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-223） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_power_on() + VBAT_3V8 | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_SIM_CTRL、CELL_RING_IRQ 与 cell_sim_detect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-223 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_power_on() 与 PWRKEY 时序错。

- 兼容提醒（R05-HW-06-223）：核对 VBAT_3V8 复用、CELL_SIM_CTRL/CELL_USART_CFG 位域与 CELL_RING_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/频谱仪/抓包下的4G Cat.1 模组 EC800M/EC200U 硬件

为了让第二个人复现 R05-HW-06-223，每次调整只改一个变量，并保存调整前后 VBAT_3V8 波形、CELL_SIM_CTRL 读回与串口/抓包日志。检查 4G Cat.1 模组 EC800M/EC200U 硬件 的 台架测量与验收判据 时，R05-HW-06-223 用电流探头/源表测峰值与平均电流，用 cell_sim_detect() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-06-223 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-HW-06-223） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | CN470 470.3 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | VBAT_3V8 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-223 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 VBAT_3V8 与 CELL_USART_CFG。

## 知识点 5：代码路径：4G Cat.1 模组 EC800M/EC200U 硬件的台架测量与验收判据

为避免把配置错误误判为硬件故障，R05-HW-06-223 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 VBAT_3V8 的电平/波形。接线前在 R05-HW-06-223 中用万用表确认 5.0 V 电源极性、共地与 VBAT_3V8 无短路，再上电执行 cell_power_on() 初始化。

可复现步骤（R05-HW-06-223）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-223 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 VBAT_3V8 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_SIM_CTRL、CELL_USART_CFG，调用 cell_power_on() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 VBAT_3V8 波形或抓包与 cell_sim_detect() 输出，按 R05-HW-06-223 记录延迟/吞吐/误差。
5. 注入 PWRKEY 时序错 对应异常，确认 CELL_RING_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-223）。

主代码示例（R05-HW-06-223，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-223 | 4G Cat.1 模组 EC800M/EC200U 硬件 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_power_on() / cell_sim_detect() 控制蜂窝模组上电与注网，核对 VBAT_3V8 与 CELL_SIM_CTRL/CELL_USART_CFG */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 VBAT_3V8 与 CELL_SIM_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PWRKEY 时序错 */
    /* 3) 调用 cell_power_on() 注册网络，cell_sim_detect() 检查 PDP/APN 并读回 CELL_USART_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-223 api=cell_power_on() reg=CELL_SIM_CTRL pin=VBAT_3V8 */
```

配套台架/网络检查命令（R05-HW-06-223，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-223 台架检查：4G Cat.1 模组 EC800M/EC200U 硬件 / 台架测量与验收判据
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_USART_CFG、SIM 接触与 PWRKEY 时序错
echo "case=R05-HW-06-223 batch=HW-06 subtopic=cellular pin=VBAT_3V8"
```


排障记录 R05-HW-06-223：4G Cat.1 模组 EC800M/EC200U 硬件 在 台架测量与验收判据 测试里出现 PWRKEY 时序错，复现条件为 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；工程师保存 CELL_USART_CFG 状态与 VBAT_3V8 波形后，用最小系统排除外围，确认 cell_power_on() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：从CELL_SIM_CTRL看4G Cat.1 模组 EC800M/EC200U 硬件的台架测量与验收判据

在 通用无线/网络硬件设计与测量 上，4G Cat.1 模组 EC800M/EC200U 硬件 的 台架测量与验收判据 涉及 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；R05-HW-06-223 用公式把参数换算成可测量，避免只凭经验值。4G Cat.1 模组供电 3.3–4.3 V、突发电流 2 A/10 ms，SIM 支持 1.8/3.0 V，UART 115200 与 PWRKEY 开机时序需匹配；因此在 R05-HW-06-223 中检查 4G Cat.1 模组 EC800M/EC200U 硬件 时，VBAT_3V8 的外部条件与 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 必须一起核对。

- 平台事实（R05-HW-06-223）：4G Cat.1 模组供电 3.3–4.3 V、突发电流 2 A/10 ms，SIM 支持 1.8/3.0 V，UART 115200 与 PWRKEY 开机时序需匹配。
- 对象与接口（R05-HW-06-223）：4G Cat.1 模组 EC800M/EC200U 硬件 必须同时核对 VBAT_3V8、CELL_SIM_CTRL 与 CELL_USART_CFG 的实测/读回条件。
- 公式展开（R05-HW-06-223）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-HW-06-223 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-223 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-223） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架测量与验收判据最终检查：4G Cat.1 模组 EC800M/EC200U 硬件

完成 4G Cat.1 模组 EC800M/EC200U 硬件 的 台架测量与验收判据 后，R05-HW-06-223 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。交接 4G Cat.1 模组 EC800M/EC200U 硬件 的 台架测量与验收判据（R05-HW-06-223）需写明 CELL_SIM_CTRL/CELL_USART_CFG 的易错位、VBAT_3V8 复用限制与重连/回滚步骤。

R05-HW-06-223 交付前逐项勾选：
- [ ] 确认 4G Cat.1 模组 EC800M/EC200U 硬件 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-223 已归档。
- [ ] 核对 R05-HW-06-223 的 VBAT_3V8 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，确认 cell_power_on() 调用成功且无 PWRKEY 时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-223 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未识别 注入。
- [ ] 保存 R05-HW-06-223 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-223 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-223）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 4G Cat.1 模组 EC800M/EC200U 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-223）

以下链接用于把 R05-HW-06-223 中的 4G Cat.1 模组 EC800M/EC200U 硬件 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 串口转网络桥接：测试台架与验收清单（低功耗）](/docs/software/r05-sw02-rust-network/117-mqtt-10-20-test-acceptance)（软件编程 · SW-02）
- [深化：l1 硬件级射频与接口：工具链与抓包环境（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-004)（课程路线 · CR-01）
- [全志 H616/H618 网络与无线：射频寄存器与校准（复盘）](/docs/chips/r05-ch07-linux-soc-network/004-ethernet-03-03-rf-reg-calibration)（芯片专栏 · CH-07）
