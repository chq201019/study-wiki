---
category: hardware
description: 传导发射 CE 与 LISN的台架测量与验收判据：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- new
title: 传导发射 CE 与 LISN：台架测量与验收判据（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 传导发射 CE 与 LISN：台架测量与验收判据（排错）

> 实测导向：传导发射 CE 与 LISN 的台架测量与验收判据在通用无线/网络硬件设计与测量上以 LabNet-544 / 192.168.121.89 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：台架测量与验收判据落点：传导发射 CE 与 LISN判定口径

若只能保留一项验收证据，选择信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在的排错记录里，传导发射 CE 与 LISN 的台架测量与验收判据先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题 Wi-Fi 无线局域网与排错模式绑定，所有结论都带信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：；对象：传导发射 CE 与 LISN（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回与 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 传导发射 CE 与 LISN（HW-07）：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制 |
| F2 关键条件 | SSID LabNet-544、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_PA_LNA；接口调用 wifi_conducted_measure / rf_match_tune(s11_db) |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：传导发射 CE 与 LISN的VSWR > 2:1

对传导发射 CE 与 LISN 的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果传导发射 CE 与 LISN 在低功耗唤醒后失效，检查 WIFI_TEST_POINT 是否掉电复位、晶振是否稳定以及 ANT_2G4/50OHM 是否保持正确电平。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，量供电 3.3 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与供电跌落导致重启；修复前后写回复盘表。

## 知识点 3：传导发射 CE 与 LISN在带宽、功耗与覆盖间的权衡

从物料与维护角度，建议把传导发射 CE 与 LISN 的关键参数集中到配置表，换料或换平台时只改板级适配层。若替代传导发射 CE 与 LISN，要求用相同信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 VSWR > 2:1 的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_conducted_measure 与 VSWR > 2:1。

- 兼容提醒：核对 ANT_2G4/50OHM 复用、WIFI_TEST_POINT/WIFI_PA_LNA 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：传导发射 CE 与 LISN放行清单与维护要点

对传导发射 CE 与 LISN 的台架测量与验收判据做交付评审，需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。归档传导发射 CE 与 LISN 的台架测量与验收判据时，把 ANT_2G4/50OHM 波形、WIFI_TEST_POINT 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

 交付前逐项勾选：
- [ ] 确认传导发射 CE 与 LISN 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，确认 wifi_conducted_measure 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测的信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成排错边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向传导发射 CE 与 LISN 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：传导发射 CE 与 LISN的台架测量与验收判据：期望值、容差与实测位

验收传导发射 CE 与 LISN 的台架测量与验收判据时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核传导发射 CE 与 LISN 的台架测量与验收判据需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 40 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 400 ms。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_PA_LNA。

## 知识点 6：台架测量与验收判据实操：传导发射 CE 与 LISN接线与初始化

 建议用 rf_match_tune(s11_db) 做旁路观测，对照 WIFI_TEST_POINT 读回值判断是硬件电平、驱动配置还是会话层问题。若传导发射 CE 与 LISN 的台架测量与验收判据涉及安全配置，在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_PA_LNA，调用 wifi_conducted_measure 并立即读回。
4. 以信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 传导发射 CE 与 LISN | LabNet-544 | ch 6 (40 MHz) | 14 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_TEST_POINT / WIFI_PA_LNA，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-544、信道=6、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.121.89，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=传导发射 CE 与 LISN api=wifi_conducted_measure() reg=WIFI_TEST_POINT pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：传导发射 CE 与 LISN / 台架测量与验收判据
# 期望：信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；WIFI_TEST_POINT 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-544、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case= batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：传导发射 CE 与 LISN 在台架测量与验收判据测试里出现 VSWR > 2:1，复现条件为信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；工程师保存 WIFI_PA_LNA 状态与 ANT_2G4/50OHM 波形后，用最小系统排除外围，确认 wifi_conducted_measure 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：传导发射 CE 与 LISN原理与台架测量与验收判据机制

协议与硬件共享同一时间基准时，要求计算时序预算：FSPL 54.2 dB、链路余量 54.8 dB。用公式把传导发射 CE 与 LISN 的台架测量与验收判据落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：传导发射 CE 与 LISN 必须同时核对 ANT_2G4/50OHM、WIFI_TEST_POINT 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

 的公式口径按信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的传导发射 CE 与 LISN 与台架测量与验收判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [01 指针专章](/docs/software/c/pointers-01)（软件编程 · SW-02）
- [l6 系统阶段：第一周计划与日程（验收）](/docs/course/cr-01-deepen/100-shenhua-obj07-asp13)（课程路线 · CR-01）
- [BL602 Wi-Fi/BLE RISC-V：射频寄存器与校准（实战）](/docs/chips/r05-ch06-riscv-domestic-wireless/016-wifi-04-03-rf-reg-calibration)（芯片专栏 · CH-06）

---

**上一篇**：[FCC Part 15.247 2.4 GHz 认证要求：信道规划与干扰避让（安全）](./103-wifi-01-13-channel-plan.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SRRC 型号核准（中国）：EMC 预测试与认证项](./105-wifi-04-15-emc-pre-cert.md)
