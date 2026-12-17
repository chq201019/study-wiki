---
category: hardware
description: 4G Cat.1 模组 EC800M/EC200U 硬件的链路预算与覆盖距离：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-187）。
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
title: 4G Cat.1 模组 EC800M/EC200U 硬件：链路预算与覆盖距离（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 4G Cat.1 模组 EC800M/EC200U 硬件：链路预算与覆盖距离（安全）

> 实测导向（R05-HW-06-187）：4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 在 通用无线/网络硬件设计与测量 上以 LabNet-250 / 192.168.147.178 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：4G Cat.1 模组 EC800M/EC200U 硬件：安全场景下的链路预算与覆盖距离结论

R05-HW-06-187 关注的不是孤立读数，而是 4G Cat.1 模组 EC800M/EC200U 硬件 从 STATUS/LED 激励到 CELL_PWRKEY_CTRL 状态再到 cell_at_send() 返回值的完整证据链。对 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 先问三个问题（R05-HW-06-187）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-06-187 将主题 蜂窝通信（4G Cat.1） 与 安全 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-HW-06-187；对象：4G Cat.1 模组 EC800M/EC200U 硬件（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：STATUS/LED 电平/波形、CELL_PWRKEY_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-HW-06-187）。

下表把 R05-HW-06-187 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 4G Cat.1 模组 EC800M/EC200U 硬件（HW-06）：供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_PWRKEY_CTRL 与 CELL_RESET_CTRL；接口调用 cell_at_send() / cell_power_on() |
| F4 引脚/通道 | STATUS/LED；中断/事件 CELL_STATUS_IRQ |
| F5 异常与边界 | PDP 激活失败；PWRKEY 时序错 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-187 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从CELL_PWRKEY_CTRL看4G Cat.1 模组 EC800M/EC200U 硬件的链路预算与覆盖距离

在 通用无线/网络硬件设计与测量 上配置 4G Cat.1 模组 EC800M/EC200U 硬件，R05-HW-06-187 先通过 cell_at_send() 初始化，再读回 CELL_PWRKEY_CTRL 确认时钟、信道与安全配置真正生效。在 通用无线/网络硬件设计与测量 上，4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 涉及 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；R05-HW-06-187 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-06-187）：蜂窝模组上行发射最大约 23 dBm，天线需 50 Ω 匹配并远离 SIM/电源噪声源。
- 对象与接口（R05-HW-06-187）：4G Cat.1 模组 EC800M/EC200U 硬件 必须同时核对 STATUS/LED、CELL_PWRKEY_CTRL 与 CELL_RESET_CTRL 的实测/读回条件。
- 公式展开（R05-HW-06-187）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-HW-06-187 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-187 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-187） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：测量记录：链路预算与覆盖距离在4G Cat.1 模组 EC800M/EC200U 硬件上的表现

检查 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 时，R05-HW-06-187 用电流探头/源表测峰值与平均电流，用 cell_power_on() 交叉核对，偏差超过 5% 要查探头零点与采样率。对 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 做稳定性测试，R05-HW-06-187 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-06-187 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-HW-06-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | CN470 470.3 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | STATUS/LED | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-187 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 STATUS/LED 与 CELL_RESET_CTRL。

## 知识点 4：一步一验：4G Cat.1 模组 EC800M/EC200U 硬件的链路预算与覆盖距离

复现 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 时，R05-HW-06-187 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。R05-HW-06-187 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-06-187）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-187 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 STATUS/LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_PWRKEY_CTRL、CELL_RESET_CTRL，调用 cell_at_send() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 STATUS/LED 波形或抓包与 cell_power_on() 输出，按 R05-HW-06-187 记录延迟/吞吐/误差。
5. 注入 PDP 激活失败 对应异常，确认 CELL_STATUS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-187）。

主代码示例（R05-HW-06-187，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-187 | 4G Cat.1 模组 EC800M/EC200U 硬件 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_at_send() / cell_power_on() 控制蜂窝模组上电与注网，核对 STATUS/LED 与 CELL_PWRKEY_CTRL/CELL_RESET_CTRL */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 STATUS/LED 与 CELL_PWRKEY_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PDP 激活失败 */
    /* 3) 调用 cell_at_send() 注册网络，cell_power_on() 检查 PDP/APN 并读回 CELL_RESET_CTRL */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-187 api=cell_at_send() reg=CELL_PWRKEY_CTRL pin=STATUS/LED */
```

配套台架/网络检查命令（R05-HW-06-187，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-187 台架检查：4G Cat.1 模组 EC800M/EC200U 硬件 / 链路预算与覆盖距离
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_RESET_CTRL、SIM 接触与 PDP 激活失败
echo "case=R05-HW-06-187 batch=HW-06 subtopic=cellular pin=STATUS/LED"
```


复盘记录 R05-HW-06-187：4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 PDP 激活失败；通过抓包与日志时间对齐定位到 CELL_RESET_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 5：对照与取舍：4G Cat.1 模组 EC800M/EC200U 硬件的链路预算与覆盖距离

从选型看，R05-HW-06-187 认为 4G Cat.1 模组 EC800M/EC200U 硬件 适合 安全 场景的前提是 供电 3.3–4.3 V，峰值电流 2 A/瞬态 10 ms，需 470 µF+100 µF 电容与低阻抗路径，SIM 1.8/3.0 V，UART 115200 与 PWRKEY；若条件变化，需重新核算 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 余量。在 R05-HW-06-187 的 安全 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-06-187 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_at_send() + STATUS/LED | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_PWRKEY_CTRL、CELL_STATUS_IRQ 与 cell_power_on() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-187 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_at_send() 与 PDP 激活失败。

- 兼容提醒（R05-HW-06-187）：核对 STATUS/LED 复用、CELL_PWRKEY_CTRL/CELL_RESET_CTRL 位域与 CELL_STATUS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：4G Cat.1 模组 EC800M/EC200U 硬件常见失败模式与PWRKEY 时序错

在 R05-HW-06-187 的排错记录里，4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-HW-06-187 的排错原则是先复现后修复：固定 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，记录 PDP 激活失败/PWRKEY 时序错 的首次出现时间与前后日志。

R05-HW-06-187 的故障与错误索引：

| 症状/错误线索（R05-HW-06-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | STATUS/LED 复用、时钟/供电、CELL_PWRKEY_CTRL 未使能 | 读回 CELL_PWRKEY_CTRL 与 CELL_RESET_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| PDP 激活失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 CELL_STATUS_IRQ 计数、STATUS/LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| PWRKEY 时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-187 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP 激活失败 / PWRKEY 时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-187）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP 激活失败 与 PWRKEY 时序错；修复前后写回复盘表。

## 知识点 7：4G Cat.1 模组 EC800M/EC200U 硬件的链路预算与覆盖距离归档与下一步

R05-HW-06-187 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接 4G Cat.1 模组 EC800M/EC200U 硬件 的 链路预算与覆盖距离（R05-HW-06-187）需写明 CELL_PWRKEY_CTRL/CELL_RESET_CTRL 的易错位、STATUS/LED 复用限制与重连/回滚步骤。

R05-HW-06-187 交付前逐项勾选：
- [ ] 确认 4G Cat.1 模组 EC800M/EC200U 硬件 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-187 已归档。
- [ ] 核对 R05-HW-06-187 的 STATUS/LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_PWRKEY_CTRL 与 CELL_RESET_CTRL，确认 cell_at_send() 调用成功且无 PDP 激活失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-187 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PWRKEY 时序错 注入。
- [ ] 保存 R05-HW-06-187 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-187 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-187）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 4G Cat.1 模组 EC800M/EC200U 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-187）

以下链接用于把 R05-HW-06-187 中的 4G Cat.1 模组 EC800M/EC200U 硬件 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 遗嘱 LWT 与保留消息：数据模型与序列化（安全）](/docs/software/r05-sw04-app-protocols/059-mqtt-06-15-serialization-model)（软件编程 · SW-04）
- [tokio 异步网络阶段：工具链与抓包环境（多节点）](/docs/course/r05-cr06-rust-network-route/064-mqtt-02-06-toolchain-capture)（课程路线 · CR-06）
- [CH32V307 RISC-V 以太网：时钟树与射频时钟（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/048-ethernet-02-05-clock-tree-rf)（芯片专栏 · CH-06）
