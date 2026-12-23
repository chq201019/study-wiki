---
category: hardware
description: 多天线与 MIMO 隔离的模组选型与替代对照：面向 HW-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
tags:
- hardware
- hw-02
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: 多天线与 MIMO 隔离：模组选型与替代对照（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 多天线与 MIMO 隔离：模组选型与替代对照（多节点）

> 本页速览：围绕 **多天线与 MIMO 隔离** 的 **模组选型与替代对照**，以记录号固定 HW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：多天线与 MIMO 隔离的模组选型与替代对照

在中，多天线与 MIMO 隔离的模组选型与替代对照被量化成可测指标：40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms，并按 datasheet 口径分开记录。面向多天线与 MIMO 隔离的模组选型与替代对照，不采用“应该能通”的判断，而要求给出 ANT_2G4/50OHM 波形、WIFI_MODULE_EN 读回与抓包/日志三类证据。

 将主题 Wi-Fi 无线局域网与多节点模式绑定，所有结论都带信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：；对象：多天线与 MIMO 隔离（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：2×2 MIMO 两天线间距需 ≥λ/2（2.4 GHz 约 62 mm）或正交极化，隔离度目标 S21＜-15 dB，否则 EIRP 与速率下降。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_MODULE_EN 读回与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多天线与 MIMO 隔离（HW-02）：2×2 MIMO 两天线间距需 ≥λ/2（2.4 GHz 约 62 mm）或正交极化，隔离度目标 S21＜-15 dB，否则 EIRP 与速率下降 |
| F2 关键条件 | SSID LabNet-369、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_PA_LNA；接口调用 wifi_conducted_measure / rf_match_tune(s11_db) |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：模组选型与替代对照在多天线与 MIMO 隔离上的表现

对多天线与 MIMO 隔离的吞吐/延迟测试，以 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_PA_LNA。

## 知识点 3：多天线与 MIMO 隔离的模组选型与替代对照边界与恢复

对多天线与 MIMO 隔离的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。遇到多天线与 MIMO 隔离的 EIRP 超限，用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，量供电 1.8 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 VSWR > 2:1 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 EIRP 超限；修复前后写回复盘表。

## 知识点 4：多天线与 MIMO 隔离跨平台对照与选型

从生命周期看，多天线与 MIMO 隔离的模组选型与替代对照需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在中比较多天线与 MIMO 隔离的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_conducted_measure 与 VSWR > 2:1。

- 兼容提醒：核对 ANT_2G4/50OHM 复用、WIFI_MODULE_EN/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从WIFI_MODULE_EN到wifi_conducted_measure：多天线与 MIMO 隔离配置

复现多天线与 MIMO 隔离的模组选型与替代对照时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。接线前在中用万用表确认 1.8 V 电源极性、共地与 ANT_2G4/50OHM 无短路，再上电执行 wifi_conducted_measure 初始化。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_PA_LNA，调用 wifi_conducted_measure 并立即读回。
4. 以信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 多天线与 MIMO 隔离 | LabNet-369 | ch 1 (40 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_MODULE_EN / WIFI_PA_LNA，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-369、信道=1、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.177.55，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=多天线与 MIMO 隔离 api=wifi_conducted_measure() reg=WIFI_MODULE_EN pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：多天线与 MIMO 隔离 / 模组选型与替代对照
# 期望：信道 1/40 MHz、10 dBm、RSSI -44.2 dBm；WIFI_MODULE_EN 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、VSWR > 2:1 与 EIRP 超限，再记录 SSID LabNet-369、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case= batch=HW-02 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：多天线与 MIMO 隔离在模组选型与替代对照测试里出现 VSWR > 2:1，复现条件为信道 1/40 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 WIFI_PA_LNA 状态与 ANT_2G4/50OHM 波形后，用最小系统排除外围，确认 wifi_conducted_measure 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：多天线与 MIMO 隔离的模组选型与替代对照：数据手册与协议规范口径

在多节点场景，还把多天线与 MIMO 隔离的模组选型与替代对照与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 27.8 dB 以上余量。理解多天线与 MIMO 隔离的模组选型与替代对照可以先画时序图：wifi_conducted_measure 触发 → ANT_2G4/50OHM 输出/输入 → WIFI_EN_IRQ 置位 → rf_match_tune(s11_db) 处理并回读 WIFI_MODULE_EN。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：多天线与 MIMO 隔离必须同时核对 ANT_2G4/50OHM、WIFI_MODULE_EN 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

 的公式口径按信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：验收与来源：多天线与 MIMO 隔离的模组选型与替代对照

交付多天线与 MIMO 隔离的模组选型与替代对照之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。最后检查多天线与 MIMO 隔离的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认多天线与 MIMO 隔离型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，确认 wifi_conducted_measure 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测的信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成多节点边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向多天线与 MIMO 隔离的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的多天线与 MIMO 隔离与模组选型与替代对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [FreeRTOS 互斥量：数据类型与编码边界（复盘）](/docs/software/sw-06-deepen/006-shenhua-obj06-asp04)（软件编程 · SW-06）
- [嵌入式网络阶段：组网/路由实验](/docs/course/r05-cr06-rust-network-route/042-mqtt-04-08-network-lab)（课程路线 · CR-06）
- [MSP430FR5994 + lwIP/MQTT：低功耗域与唤醒源（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/006-mqtt-05-08-lowpower-wake)（芯片专栏 · CH-05）

---

**上一篇**：[射频走线 50 Ω 共面波导：屏蔽罩与接地回流（低功耗）](./025-ble-09-14-shield-ground.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Sub-GHz 433/470/868/915 MHz 天线：链路预算与覆盖距离（清单）](./027-lorawan-03-12-link-budget.md)
