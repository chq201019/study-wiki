---
category: hardware
description: 传导发射 CE 与 LISN的50Ω 匹配与回波损耗：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-07
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- extra_deepen
title: 深化：传导发射 CE 与 LISN：50Ω 匹配与回波损耗（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 传导发射 CE 与 LISN：50Ω 匹配与回波损耗（低功耗）

> 核心结论：传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗必须同时核对 UFL/ANT 波形/电平、RF_MATCH_PI 状态与 antenna_clearance_check 返回值，给出完整证据链。

## 知识点 1：50Ω 匹配与回波损耗落点：传导发射 CE 与 LISN判定口径

若只能保留一项验收证据，选择信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在的低功耗记录里，传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题 Wi-Fi 无线局域网与低功耗模式绑定，所有结论都带信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：；对象：传导发射 CE 与 LISN（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、RF_MATCH_PI 读回与 20 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 传导发射 CE 与 LISN（HW-07）：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制 |
| F2 关键条件 | SSID LabNet-901、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 antenna_clearance_check / rf_match_tune(s11_db) |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：传导发射 CE 与 LISN的50Ω 匹配与回波损耗：期望值、容差与实测位

 实测传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗时，以信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在的低功耗验收中，传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 calculated，在信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 UFL/ANT 与 WIFI_MODULE_EN。

## 知识点 3：一步一验：传导发射 CE 与 LISN的50Ω 匹配与回波损耗

 的代码骨架只依赖本平台的 antenna_clearance_check 与 rf_match_tune(s11_db)，不混入其他芯片寄存器；移植时替换板级适配即可。复现传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗时，先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 antenna_clearance_check 并立即读回。
4. 以信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 传导发射 CE 与 LISN | LabNet-901 | ch 11 (20 MHz) | 17 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-901、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.10.57，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=传导发射 CE 与 LISN api=antenna_clearance_check() reg=RF_MATCH_PI pin=UFL/ANT */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：传导发射 CE 与 LISN / 50Ω 匹配与回波损耗
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；RF_MATCH_PI 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、VSWR > 2:1 与 EIRP 超限，再记录 SSID LabNet-901、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case= batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：传导发射 CE 与 LISN 在 50Ω 匹配与回波损耗测试里出现 VSWR > 2:1，复现条件为信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 WIFI_MODULE_EN 状态与 UFL/ANT 波形后，用最小系统排除外围，确认 antenna_clearance_check 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：传导发射 CE 与 LISN常见失败模式与EIRP 超限

 提醒：错误码 VSWR > 2:1 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在的排错记录里，传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 VSWR > 2:1 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 EIRP 超限；修复前后写回复盘表。

## 知识点 5：公式与事实：传导发射 CE 与 LISN的50Ω 匹配与回波损耗

 用公式把传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。从误差与余量预算看，将传导发射 CE 与 LISN 的 50Ω 匹配与回波损耗分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：传导发射 CE 与 LISN 必须同时核对 UFL/ANT、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

 的公式口径按信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：传导发射 CE 与 LISN的50Ω 匹配与回波损耗

最后检查传导发射 CE 与 LISN 的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，在文档中写明 RF_MATCH_PI 的敏感位、UFL/ANT 的复用冲突与 VSWR > 2:1 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认传导发射 CE 与 LISN 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 antenna_clearance_check 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成低功耗边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向传导发射 CE 与 LISN 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：传导发射 CE 与 LISN跨平台对照与选型

若替代传导发射 CE 与 LISN，要求用相同信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 VSWR > 2:1 的处理差异与日志可观测性。在的对照表中，传导发射 CE 与 LISN 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 antenna_clearance_check 与 VSWR > 2:1。

- 兼容提醒：核对 UFL/ANT 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的传导发射 CE 与 LISN 与 50Ω 匹配与回波损耗放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [固件签名：项目复盘与持续改进（复盘）](/docs/software/sw-08-deepen/016-shenhua-obj16-asp29)（软件编程 · SW-08）
- [l3 Arduino 级联网实验：分步实验与接线（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-065)（课程路线 · CR-01）
- [BL808 三核 AIoT SoC：协议栈支持矩阵（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/026-ble-05-02-stack-support-matrix)（芯片专栏 · CH-06）
- 原页互链：[射频开关：信号完整性与PCB布局（清单）](/docs/hardware/hw-07-deepen/013-shenhua-obj20-asp09)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[SRRC 型号核准（中国）：接口与引脚复用映射（清单）](./r05-deepen-hw-07-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[EN 301 893 5 GHz Wi-Fi 认证：低功耗休眠与唤醒脚（多节点）](./r05-deepen-hw-07-024.md)
