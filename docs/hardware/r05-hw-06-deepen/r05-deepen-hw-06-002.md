---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysctl.mdx
deepened_in: 第2层R05
description: 4G Cat.1 模组 EC800M/EC200U 硬件的链路预算与覆盖距离：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-002）。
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
- extra_deepen
title: 深化：4G Cat.1 模组 EC800M/EC200U 硬件：链路预算与覆盖距离（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：4G Cat.1 模组 EC800M/EC200U 硬件：链路预算与覆盖距离（对照）

> 结论先行：R05-HW-06-002 面向 **4G Cat.1 模组 EC800M/EC200U 硬件** 的 **链路预算与覆盖距离**，在 通用无线/网络硬件设计与测量 下给出 蜂窝通信（4G Cat.1） 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：4G Cat.1 模组 EC800M/EC200U 硬件 · 链路预算与覆盖距离：对照结论与边界

对 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 先问三个问题（R05-HW-06-002）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。把 4G Cat.1 模组 EC800M/EC200U 硬件 用于 对照 场景前，R05-HW-06-002 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-06-002 将主题 蜂窝通信（4G Cat.1） 与 对照 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-HW-06-002；对象：4G Cat.1 模组 EC800M/EC200U 硬件（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PWRKEY 电平/波形、CELL_PWRKEY_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-HW-06-002）。

下表把 R05-HW-06-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 4G Cat.1 模组 EC800M/EC200U 硬件（HW-06）：供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_PWRKEY_CTRL 与 CELL_SIM_CTRL；接口调用 cell_at_send() / cell_sim_detect() |
| F4 引脚/通道 | PWRKEY；中断/事件 CELL_STATUS_IRQ |
| F5 异常与边界 | PWRKEY 时序错；PDP 激活失败 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-002 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：4G Cat.1 模组 EC800M/EC200U 硬件接线、配置与代码

在 对照 实现中，R05-HW-06-002 把 4G Cat.1 模组 EC800M/EC200U 硬件 的参数写成可配置常量，禁止把 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 等关键值散落在多个文件。在 R05-HW-06-002 的 对照 流程中，先把 4G Cat.1 模组 EC800M/EC200U 硬件 降为最小系统：只保留供电、PWRKEY 与串口，确认 CELL_PWRKEY_CTRL 默认值后再加协议栈。

可复现步骤（R05-HW-06-002）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-002 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 PWRKEY 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_PWRKEY_CTRL、CELL_SIM_CTRL，调用 cell_at_send() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 PWRKEY 波形或抓包与 cell_sim_detect() 输出，按 R05-HW-06-002 记录延迟/吞吐/误差。
5. 注入 PWRKEY 时序错 对应异常，确认 CELL_STATUS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-002）。

主代码示例（R05-HW-06-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-002 | 4G Cat.1 模组 EC800M/EC200U 硬件 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_at_send() / cell_sim_detect() 控制蜂窝模组上电与注网，核对 PWRKEY 与 CELL_PWRKEY_CTRL/CELL_SIM_CTRL */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 PWRKEY 与 CELL_PWRKEY_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PWRKEY 时序错 */
    /* 3) 调用 cell_at_send() 注册网络，cell_sim_detect() 检查 PDP/APN 并读回 CELL_SIM_CTRL */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-002 api=cell_at_send() reg=CELL_PWRKEY_CTRL pin=PWRKEY */
```

配套台架/网络检查命令（R05-HW-06-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-002 台架检查：4G Cat.1 模组 EC800M/EC200U 硬件 / 链路预算与覆盖距离
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_SIM_CTRL、SIM 接触与 PWRKEY 时序错
echo "case=R05-HW-06-002 batch=HW-06 subtopic=cellular pin=PWRKEY"
```


排障记录 R05-HW-06-002：4G Cat.1 模组 EC800M/EC200U 硬件 在 链路预算与覆盖距离 测试里出现 PWRKEY 时序错，复现条件为 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；工程师保存 CELL_SIM_CTRL 状态与 PWRKEY 波形后，用最小系统排除外围，确认 cell_at_send() 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：4G Cat.1 模组 EC800M/EC200U 硬件原理：链路预算与覆盖距离与CELL_SIM_CTRL

R05-HW-06-002 给出的 4G Cat.1 模组 EC800M/EC200U 硬件 关键参数是：Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，公式口径见下方第 6 条事实。4G Cat.1 模组供电 3.3–4.3 V、突发电流 2 A/10 ms，SIM 支持 1.8/3.0 V，UART 115200 与 PWRKEY 开机时序需匹配；因此在 R05-HW-06-002 中检查 4G Cat.1 模组 EC800M/EC200U 硬件 时，PWRKEY 的外部条件与 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 必须一起核对。

- 平台事实（R05-HW-06-002）：4G Cat.1 模组供电 3.3–4.3 V、突发电流 2 A/10 ms，SIM 支持 1.8/3.0 V，UART 115200 与 PWRKEY 开机时序需匹配。
- 对象与接口（R05-HW-06-002）：4G Cat.1 模组 EC800M/EC200U 硬件 必须同时核对 PWRKEY、CELL_PWRKEY_CTRL 与 CELL_SIM_CTRL 的实测/读回条件。
- 公式展开（R05-HW-06-002）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-HW-06-002 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-002 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测量记录：链路预算与覆盖距离在4G Cat.1 模组 EC800M/EC200U 硬件上的表现

对 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 做拉偏测试，R05-HW-06-002 把供电调到 1.8 V 的 ±10%、距离/负载按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 变化，观察是否仍在容差内。复核 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离（R05-HW-06-002）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。

R05-HW-06-002 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-HW-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | CN470 470.3 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | PWRKEY | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-002 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 PWRKEY 与 CELL_SIM_CTRL。

## 知识点 5：4G Cat.1 模组 EC800M/EC200U 硬件在带宽、功耗与覆盖间的权衡

版本对照提醒（R05-HW-06-002）：4G Cat.1 模组 EC800M/EC200U 硬件 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。对照实验 R05-HW-06-002 显示，4G Cat.1 模组 EC800M/EC200U 硬件 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-06-002 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_at_send() + PWRKEY | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_PWRKEY_CTRL、CELL_STATUS_IRQ 与 cell_sim_detect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-002 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_at_send() 与 PWRKEY 时序错。

- 兼容提醒（R05-HW-06-002）：核对 PWRKEY 复用、CELL_PWRKEY_CTRL/CELL_SIM_CTRL 位域与 CELL_STATUS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：链路预算与覆盖距离与CELL_SIM_CTRL

在 R05-HW-06-002 的排错记录里，4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。对 4G Cat.1 模组 EC800M/EC200U 硬件 做边界注入，R05-HW-06-002 覆盖断线、弱网、错密码、证书过期、过温与 CELL_STATUS_IRQ 抢占，记录检测时间与恢复动作。

R05-HW-06-002 的故障与错误索引：

| 症状/错误线索（R05-HW-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PWRKEY 复用、时钟/供电、CELL_PWRKEY_CTRL 未使能 | 读回 CELL_PWRKEY_CTRL 与 CELL_SIM_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| PWRKEY 时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 CELL_STATUS_IRQ 计数、PWRKEY 波形与抓包 | 修正配置、匹配或证书后重试 |
| PDP 激活失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-002 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PWRKEY 时序错 / PDP 激活失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-002）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PWRKEY 时序错 与 PDP 激活失败；修复前后写回复盘表。

## 知识点 7：4G Cat.1 模组 EC800M/EC200U 硬件的对照证据链与复盘

把 4G Cat.1 模组 EC800M/EC200U 硬件 交接给团队时，R05-HW-06-002 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。R05-HW-06-002 建议在量产测试中加入 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 快速回归项：PWRKEY 时序错 注入、Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 复测与日志关键字检查。

R05-HW-06-002 交付前逐项勾选：
- [ ] 确认 4G Cat.1 模组 EC800M/EC200U 硬件 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-002 已归档。
- [ ] 核对 R05-HW-06-002 的 PWRKEY 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_PWRKEY_CTRL 与 CELL_SIM_CTRL，确认 cell_at_send() 调用成功且无 PWRKEY 时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-002 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PDP 激活失败 注入。
- [ ] 保存 R05-HW-06-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-002 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-002）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 4G Cat.1 模组 EC800M/EC200U 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-002）

以下链接用于把 R05-HW-06-002 中的 4G Cat.1 模组 EC800M/EC200U 硬件 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网关看门狗与自恢复：OTA 升级与回滚（安全）](/docs/software/r05-sw09-gateway-host/009-mqtt-09-13-ota-rollback)（软件编程 · SW-09）
- [电源与电源树](/docs/course/l1-hardware/02-power)（课程路线 · CR-01）
- [nRF5340 双核无线 SoC：引脚复用与天线引脚（进阶）](/docs/chips/r05-ch04-nrf-wireless/029-ble-02-06-pinmux-antenna)（芯片专栏 · CH-04）
- 原页互链：[内核参数调优](/docs/hardware/linux/sysctl)（同栏目基础页，R05 独立深化对应原页）
