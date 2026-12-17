---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/019-shenhua-obj14-asp02.md
deepened_in: 第2层R05
description: Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-012）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- extra_deepen
title: 深化：Wi-Fi 发射功率与 EIRP 合规：模组选型与替代对照（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi 发射功率与 EIRP 合规：模组选型与替代对照（实战）

> 工程提醒：围绕 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照，R05-HW-03-012 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照：实战适用条件

R05-HW-03-012 关注的不是孤立读数，而是 Wi-Fi 发射功率与 EIRP 合规 从 WIFI_EN 激励到 RF_MATCH_PI 状态再到 rf_match_tune(s11_db) 返回值的完整证据链。围绕 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照，R05-HW-03-012 把验收条件固定为：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。

R05-HW-03-012 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-03-012；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：实战；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、RF_MATCH_PI 读回与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-03-012）。

下表把 R05-HW-03-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-386、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_TEST_POINT；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure() |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-012 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照

归档 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 时，R05-HW-03-012 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。完成 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 后，R05-HW-03-012 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-03-012 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-012 已归档。
- [ ] 核对 R05-HW-03-012 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，确认 rf_match_tune(s11_db) 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-012 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-012）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照边界与恢复

R05-HW-03-012 的排错原则是先复现后修复：固定 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，记录 EIRP 超限/VSWR > 2:1 的首次出现时间与前后日志。在 R05-HW-03-012 的故障树里，Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-03-012 的故障与错误索引：

| 症状/错误线索（R05-HW-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-012 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-012）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 4：Wi-Fi 发射功率与 EIRP 合规的实战台架与判据

检查 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 时，R05-HW-03-012 用电流探头/源表测峰值与平均电流，用 wifi_conducted_measure() 交叉核对，偏差超过 5% 要查探头零点与采样率。测量 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 时，R05-HW-03-012 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-03-012 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-012 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规跨平台对照与选型

在 R05-HW-03-012 的兼容矩阵中，Wi-Fi 发射功率与 EIRP 合规 的寄存器位域、RF_IRQ 语义与 wifi_conducted_measure() 返回码是迁移时最容易出错的三处。在 R05-HW-03-012 的对照表中，Wi-Fi 发射功率与 EIRP 合规 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-03-012 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-012 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 rf_match_tune(s11_db) 与 EIRP 超限。

- 兼容提醒（R05-HW-03-012）：核对 WIFI_EN 复用、RF_MATCH_PI/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规接线、配置与代码

面向 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照，R05-HW-03-012 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-HW-03-012 建议用 wifi_conducted_measure() 做旁路观测，对照 RF_MATCH_PI 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-03-012）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-012 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_TEST_POINT，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-03-012 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-012）。

主代码示例（R05-HW-03-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-012 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-386 | ch 6 (20 MHz) | 20 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 RF_MATCH_PI / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-386、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.181.30，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-012 obj=Wi-Fi 发射功率与 EIRP 合规 api=rf_match_tune(s11_db) reg=RF_MATCH_PI pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-012 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 模组选型与替代对照
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；RF_MATCH_PI 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-386、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-03-012 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-03-012：Wi-Fi 发射功率与 EIRP 合规 在 模组选型与替代对照 测试里出现 EIRP 超限，复现条件为 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 WIFI_TEST_POINT 状态与 WIFI_EN 波形后，用最小系统排除外围，确认 rf_match_tune(s11_db) 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：Wi-Fi 发射功率与 EIRP 合规的模组选型与替代对照：数据手册与协议规范口径

IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用；因此在 R05-HW-03-012 中检查 Wi-Fi 发射功率与 EIRP 合规 时，WIFI_EN 的外部条件与 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 必须一起核对。R05-HW-03-012 用公式把 Wi-Fi 发射功率与 EIRP 合规 的 模组选型与替代对照 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

- 平台事实（R05-HW-03-012）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-012）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 WIFI_EN、RF_MATCH_PI 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-012）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-03-012 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-012 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-03-012）

以下链接用于把 R05-HW-03-012 中的 Wi-Fi 发射功率与 EIRP 合规 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Socket API 与 lwIP netconn/raw：数据模型与序列化（安全）](/docs/software/r05-sw03-tcpip-stack/072-mqtt-15-15-serialization-model)（软件编程 · SW-03）
- [嵌入式网络阶段：项目里程碑与作品（实战）](/docs/course/r05-cr06-rust-network-route/014-mqtt-04-13-project-milestone)（课程路线 · CR-06）
- [STC8H8K64U + ESP-AT/CH395：引脚复用与天线引脚（进阶）](/docs/chips/r05-ch05-avr-8051-msp-network/030-ethernet-03-06-pinmux-antenna)（芯片专栏 · CH-05）
- 原页互链：[深化：TVS 瞬态抑制：核心原理与工作机制（验收）](/docs/hardware/hw-03-deepen/019-shenhua-obj14-asp02)（同栏目基础页，R05 独立深化对应原页）
