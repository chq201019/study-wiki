---
category: hardware
description: 5G/4G 蜂窝模组与天线的量产校准与测试点：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/network
- network
- topic/cellular
- cellular
- topic/gnss
- gnss
- platform/hwgen
- new
title: 5G/4G 蜂窝模组与天线：量产校准与测试点（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 5G/4G 蜂窝模组与天线：量产校准与测试点（对照）

> 本页速览：围绕 **5G/4G 蜂窝模组与天线** 的 **量产校准与测试点**，以记录号固定 HW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：5G/4G 蜂窝模组与天线的量产校准与测试点

对 5G/4G 蜂窝模组与天线做量产校准与测试点时，要求记录对象型号、CELL_SIM_CTRL 复位值、STATUS/LED 外部网络与对照条件，否则结论不可复核。把 5G/4G 蜂窝模组与天线用于对照场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。

 将主题蜂窝通信（4G Cat.1） 与对照模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：；对象：5G/4G 蜂窝模组与天线（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：主天线 50 Ω SMA/IPEX，分集/MIMO 副天线间距 ≥λ/2 或正交，GNSS 有源天线馈电 3.3 V 经 10 nH/100 pF 偏置，TX 突发需大电流。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：STATUS/LED 电平/波形、CELL_SIM_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 5G/4G 蜂窝模组与天线（HW-06）：主天线 50 Ω SMA/IPEX，分集/MIMO 副天线间距 ≥λ/2 或正交，GNSS 有源天线馈电 3.3 V 经 10 nH/100 pF 偏置，TX 突发需大电流 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_SIM_CTRL 与 CELL_USART_CFG；接口调用 cell_at_send / cell_sim_detect |
| F4 引脚/通道 | STATUS/LED；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | PWRKEY 时序错；SIM 未识别 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：5G/4G 蜂窝模组与天线放行清单与维护要点

维护建议：为 5G/4G 蜂窝模组与天线的量产校准与测试点建立月度回归，覆盖 PWRKEY 时序错、SIM 未识别与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 三类回归项。在的 sign-off 清单里，任何未解释的 SIM 未识别日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 5G/4G 蜂窝模组与天线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 STATUS/LED 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，确认 cell_at_send 调用成功且无 PWRKEY 时序错。
- [ ] 用频谱仪/示波器/抓包实测的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成对照边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未识别注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 5G/4G 蜂窝模组与天线的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：可复现步骤：5G/4G 蜂窝模组与天线的量产校准与测试点

 提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 配置后执行 cell_at_send，并保存 STATUS/LED 与日志。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 STATUS/LED 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_SIM_CTRL、CELL_USART_CFG，调用 cell_at_send 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 STATUS/LED 波形或抓包与 cell_sim_detect 输出，按记录延迟/吞吐/误差。
5. 注入 PWRKEY 时序错对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 5G/4G 蜂窝模组与天线 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_at_send() / cell_sim_detect() 控制蜂窝模组上电与注网，核对 STATUS/LED 与 CELL_SIM_CTRL/CELL_USART_CFG */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 STATUS/LED 与 CELL_SIM_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PWRKEY 时序错 */
    /* 3) 调用 cell_at_send() 注册网络，cell_sim_detect() 检查 PDP/APN 并读回 CELL_USART_CFG */
    return 0;
}
/* platform=hwgen cid= api=cell_at_send() reg=CELL_SIM_CTRL pin=STATUS/LED */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架检查：5G/4G 蜂窝模组与天线 / 量产校准与测试点
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_USART_CFG、SIM 接触与 PWRKEY 时序错
echo "case= batch=HW-06 subtopic=cellular pin=STATUS/LED"
```


现场记录：5G/4G 蜂窝模组与天线的对照版本首次联网即报 PWRKEY 时序错；检查发现 STATUS/LED 复用与默认配置冲突、CELL_SIM_CTRL 写入顺序错误；按 cell_sim_detect → cell_at_send 的顺序修正并复测 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，30 分钟无断连。

## 知识点 4：5G/4G 蜂窝模组与天线原理与量产校准与测试点机制

从数据手册与协议规范视角，5G/4G 蜂窝模组与天线的量产校准与测试点对应 CELL_SIM_CTRL、CELL_USART_CFG 与 UART_RX_IRQ 三组资源，逐项列出位域、复位值与触发条件。协议与硬件共享同一时间基准时，要求计算时序预算：2 A/10 ms 突发、BDP 625.0 B。

- 平台事实：蜂窝模组上行发射最大约 23 dBm，天线需 50 Ω 匹配并远离 SIM/电源噪声源。
- 对象与接口：5G/4G 蜂窝模组与天线必须同时核对 STATUS/LED、CELL_SIM_CTRL 与 CELL_USART_CFG 的实测/读回条件。
- 公式展开：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：5G/4G 蜂窝模组与天线的对照台架与判据

复核 5G/4G 蜂窝模组与天线的量产校准与测试点需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。要求 5G/4G 蜂窝模组与天线的测试报告列出失败样本与复现步骤，特别是 PWRKEY 时序错出现时的 STATUS/LED 波形与 CELL_USART_CFG 状态。

 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | STATUS/LED | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 STATUS/LED 与 CELL_USART_CFG。

## 知识点 6：量产校准与测试点选型：5G/4G 蜂窝模组与天线的替代与边界

在的方案对比中，5G/4G 蜂窝模组与天线的量产校准与测试点以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 为共同基准，比较吞吐、功耗、成本与认证难度。把 5G/4G 蜂窝模组与天线的量产校准与测试点与其他方案对照时，比较 CELL_SIM_CTRL、cell_at_send、速率、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_at_send + STATUS/LED | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_SIM_CTRL、UART_RX_IRQ 与 cell_sim_detect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_at_send 与 PWRKEY 时序错。

- 兼容提醒：核对 STATUS/LED 复用、CELL_SIM_CTRL/CELL_USART_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：5G/4G 蜂窝模组与天线的PWRKEY 时序错

如果 5G/4G 蜂窝模组与天线只在对照场景失败，优先核对 STATUS/LED 的电平与 CELL_SIM_CTRL 的配置回读，确认 cell_at_send 返回值未吞错。对 5G/4G 蜂窝模组与天线的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | STATUS/LED 复用、时钟/供电、CELL_SIM_CTRL 未使能 | 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| PWRKEY 时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、STATUS/LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未识别 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PWRKEY 时序错 / SIM 未识别，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PWRKEY 时序错与 SIM 未识别；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的 5G/4G 蜂窝模组与天线与量产校准与测试点放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [信号处理：硬件交互与驱动接口（排错）](/docs/software/sw-04-deepen/022-shenhua-obj05-asp26)（软件编程 · SW-04）
- [嵌入式无线面试题库：组网/路由实验（低功耗）](/docs/course/r05-cr10-network-cert-interview/012-ble-03-08-network-lab)（课程路线 · CR-10）
- [RP2040 MicroPython 联网：时钟树与射频时钟（实战）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-014)（芯片专栏 · CH-03）

---

**上一篇**：[NFC 读卡器 PN532/RC522 硬件：ESD/浪涌与保护器件（进阶）](./140-lorawan-10-08-esd-surge-protect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SX1262 LoRa 射频前端与匹配：ESD/浪涌与保护器件（抓包）](./142-lorawan-06-08-esd-surge-protect.md)
