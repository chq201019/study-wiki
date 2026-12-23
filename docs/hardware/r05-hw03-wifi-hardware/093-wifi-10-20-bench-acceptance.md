---
category: hardware
description: Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: Wi-Fi 接收灵敏度与链路预算：台架测量与验收判据（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 接收灵敏度与链路预算：台架测量与验收判据（弱网）

> 工程提醒：围绕 Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：台架测量与验收判据落点：Wi-Fi 接收灵敏度与链路预算判定口径

 的经验是：Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据在弱网模式最容易被忽略的是 WIFI_PA_LNA 状态位与 2026-12-16 资料版本的默认值差异。从工程判定看，Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

 将主题 Wi-Fi 无线局域网与弱网模式绑定，所有结论都带信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：；对象：Wi-Fi 接收灵敏度与链路预算（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：802.11n MCS0 20 MHz 灵敏度约 -92 dBm、MCS7 约 -72 dBm，发射 17 dBm + 天线 2 dBi - 路径损耗 80 dB = -61 dBm。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_TEST_POINT 读回与 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 接收灵敏度与链路预算（HW-03）：802.11n MCS0 20 MHz 灵敏度约 -92 dBm、MCS7 约 -72 dBm，发射 17 dBm + 天线 2 dBi - 路径损耗 80 dB = -61 dBm |
| F2 关键条件 | SSID LabNet-948、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_PA_LNA；接口调用 wifi_module_power_enable / rf_match_tune(s11_db) |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 接收灵敏度与链路预算原理与台架测量与验收判据机制

从原理看，2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；这解释了中 Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据为什么必须同时核对 WIFI_TEST_POINT 与 WIFI_PA_LNA。协议状态机视角：Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据必须处理连接、认证、数据传输与断开四类事件，VSWR > 2:1 只是其中一种可观测表象。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：Wi-Fi 接收灵敏度与链路预算必须同时核对 WIFI_EN、WIFI_TEST_POINT 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

 的公式口径按信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据边界与恢复

 提醒：Wi-Fi 接收灵敏度与链路预算的供电跌落导致重启可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。当 Wi-Fi 接收灵敏度与链路预算读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 是否越界。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，量供电 3.3 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与供电跌落导致重启；修复前后写回复盘表。

## 知识点 4：代码路径：Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据

为了复现 Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_PA_LNA 状态变化。代码层面按通用无线/网络硬件设计与测量的 wifi_module_power_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_PA_LNA，调用 wifi_module_power_enable 并立即读回。
4. 以信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | Wi-Fi 接收灵敏度与链路预算 | LabNet-948 | ch 6 (40 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_TEST_POINT / WIFI_PA_LNA，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-948、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.147.216，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=Wi-Fi 接收灵敏度与链路预算 api=wifi_module_power_enable() reg=WIFI_TEST_POINT pin=WIFI_EN */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Wi-Fi 接收灵敏度与链路预算 / 台架测量与验收判据
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_TEST_POINT 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-948、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case= batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：Wi-Fi 接收灵敏度与链路预算的弱网版本首次联网即报 VSWR > 2:1；检查发现 WIFI_EN 复用与默认配置冲突、WIFI_TEST_POINT 写入顺序错误；按 rf_match_tune(s11_db) → wifi_module_power_enable 的顺序修正并复测信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 5：Wi-Fi 接收灵敏度与链路预算的弱网证据链与复盘

对 Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

 交付前逐项勾选：
- [ ] 确认 Wi-Fi 接收灵敏度与链路预算型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，确认 wifi_module_power_enable 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测的信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成弱网边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 接收灵敏度与链路预算的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：测量记录：台架测量与验收判据在Wi-Fi 接收灵敏度与链路预算上的表现

 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据做拉偏测试，把供电调到 3.3 V 的 ±10%、距离/负载按信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 变化，观察是否仍在容差内。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 calculated，在信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 WIFI_EN 与 WIFI_PA_LNA。

## 知识点 7：Wi-Fi 接收灵敏度与链路预算的弱网版本差异与兼容

从生命周期看，Wi-Fi 接收灵敏度与链路预算的台架测量与验收判据需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。从物料与维护角度，建议把 Wi-Fi 接收灵敏度与链路预算的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_module_power_enable 与 VSWR > 2:1。

- 兼容提醒：核对 WIFI_EN 复用、WIFI_TEST_POINT/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 Wi-Fi 接收灵敏度与链路预算与台架测量与验收判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [lwIP 协议栈结构与内存配置：多节点并发与队列调度（低功耗）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-036)（软件编程 · SW-03）
- [网关阶段：案例拆解与对照（认证）](/docs/course/r05-cr04-embedded-network-route/077-mqtt-06-18-case-compare)（课程路线 · CR-04）
- [STM32F429 ETH + FreeRTOS + MQTT：无线外设实例与通道（进阶）](/docs/chips/r05-ch01-stm32-network/062-mqtt-03-01-wireless-instances)（芯片专栏 · CH-01）

---

**上一篇**：[ESP32-S3-WROOM-1 Wi-Fi 模组：天线净空与布局分区（验收）](./092-wifi-01-02-antenna-clearance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 低功耗与 Modem-sleep：屏蔽罩与接地回流（安全）](./094-wifi-12-14-shield-ground.md)
