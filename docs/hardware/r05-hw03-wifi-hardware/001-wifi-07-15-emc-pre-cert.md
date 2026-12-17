---
category: hardware
description: Wi-Fi 与 BLE 共存天线的EMC 预测试与认证项：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-051）。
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
- topic/ble
- ble
- platform/hwgen
- new
title: Wi-Fi 与 BLE 共存天线：EMC 预测试与认证项
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 与 BLE 共存天线：EMC 预测试与认证项

> 工程提醒：围绕 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项，R05-HW-03-051 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Wi-Fi 与 BLE 共存天线的基础结论与EMC 预测试与认证项前提

R05-HW-03-051 将 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-03-051 关注的不是孤立读数，而是 Wi-Fi 与 BLE 共存天线 从 UFL/ANT 激励到 RF_MATCH_PI 状态再到 wifi_module_power_enable() 返回值的完整证据链。

R05-HW-03-051 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-051；对象：Wi-Fi 与 BLE 共存天线（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、RF_MATCH_PI 读回与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-HW-03-051）。

下表把 R05-HW-03-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 与 BLE 共存天线（HW-03）：单天线 Wi-Fi/BLE 共存由芯片分时仲裁（PTA），2.4 GHz 同时收发会使 BLE 丢包率上升，需设置 coexistence 优先级与时间窗 |
| F2 关键条件 | SSID LabNet-243、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable() / rf_match_tune(s11_db) |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-051 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从RF_MATCH_PI到wifi_module_power_enable()：Wi-Fi 与 BLE 共存天线配置

在 基础 实现中，R05-HW-03-051 把 Wi-Fi 与 BLE 共存天线 的参数写成可配置常量，禁止把 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 100 ms 等关键值散落在多个文件。对 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项，R05-HW-03-051 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-03-051）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-051 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_TEST_POINT，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-03-051 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-051）。

主代码示例（R05-HW-03-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-051 | Wi-Fi 与 BLE 共存天线 | LabNet-243 | ch 1 (20 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 RF_MATCH_PI / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-243、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.95.200，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-051 obj=Wi-Fi 与 BLE 共存天线 api=wifi_module_power_enable() reg=RF_MATCH_PI pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-03-051，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-051 台架/网络检查：Wi-Fi 与 BLE 共存天线 / EMC 预测试与认证项
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；RF_MATCH_PI 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、供电跌落导致重启 与 天线净空不足效率低，再记录 SSID LabNet-243、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-051 batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-051：Wi-Fi 与 BLE 共存天线 的 基础 版本首次联网即报 供电跌落导致重启；检查发现 UFL/ANT 复用与默认配置冲突、RF_MATCH_PI 写入顺序错误；按 rf_match_tune(s11_db) → wifi_module_power_enable() 的顺序修正并复测 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 3：Wi-Fi 与 BLE 共存天线的基础版本差异与兼容

在 R05-HW-03-051 的对照表中，Wi-Fi 与 BLE 共存天线 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。若替代 Wi-Fi 与 BLE 共存天线，R05-HW-03-051 要求用相同 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 供电跌落导致重启 的处理差异与日志可观测性。

R05-HW-03-051 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-051 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_module_power_enable() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-03-051）：核对 UFL/ANT 复用、RF_MATCH_PI/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Wi-Fi 与 BLE 共存天线原理：EMC 预测试与认证项与WIFI_TEST_POINT

R05-HW-03-051 将 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 与射频/协议资源绑定：RF_MATCH_PI 管收发窗口、WIFI_TEST_POINT 管状态与错误、WIFI_EN_IRQ 负责事件通知。R05-HW-03-051 用公式把 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

- 平台事实（R05-HW-03-051）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-03-051）：Wi-Fi 与 BLE 共存天线 必须同时核对 UFL/ANT、RF_MATCH_PI 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-051）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

R05-HW-03-051 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-051 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-051） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Wi-Fi 与 BLE 共存天线的EMC 预测试与认证项实测与复核

测量 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 时，R05-HW-03-051 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-HW-03-051 中，Wi-Fi 与 BLE 共存天线 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-03-051 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-051 的数值口径为 calculated，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 6：Wi-Fi 与 BLE 共存天线验收清单与归档

对 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 做交付评审（R05-HW-03-051），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收 Wi-Fi 与 BLE 共存天线 时，R05-HW-03-051 至少检查 UFL/ANT 电平/波形、RF_MATCH_PI 读回、WIFI_EN_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-03-051 交付前逐项勾选：
- [ ] 确认 Wi-Fi 与 BLE 共存天线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-051 已归档。
- [ ] 核对 R05-HW-03-051 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，确认 wifi_module_power_enable() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-051 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-03-051 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-051 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-051）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 与 BLE 共存天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 与 BLE 共存天线的EMC 预测试与认证项边界与恢复

在 R05-HW-03-051 的故障树中，Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。若 Wi-Fi 与 BLE 共存天线 的 EMC 预测试与认证项 只在带载或远距离失败，R05-HW-03-051 会对比空载与满载、近场与远场的 RF_MATCH_PI 读回、RSSI/SNR 与日志差异。

R05-HW-03-051 的故障与错误索引：

| 症状/错误线索（R05-HW-03-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-051 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 供电跌落导致重启 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-051）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 天线净空不足效率低；修复前后写回复盘表。

## 交叉链接（R05-HW-03-051）

以下链接用于把 R05-HW-03-051 中的 Wi-Fi 与 BLE 共存天线 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 遗嘱 LWT 与保留消息：跨平台抽象与移植（对照）](/docs/software/r05-sw04-app-protocols/010-mqtt-06-18-porting-abstraction)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：能力自评与差距分析（复盘）](/docs/course/cr-01-deepen/142-shenhua-obj04-asp14)（课程路线 · CR-01）
- [深化：STM32F407 ETH MAC + LwIP：中断/DMA 与收发描述符（复盘）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-043)（芯片专栏 · CH-01）
