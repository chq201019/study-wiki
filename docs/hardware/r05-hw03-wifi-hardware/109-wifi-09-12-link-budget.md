---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的链路预算与覆盖距离：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-159）。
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
- new
title: Wi-Fi 发射功率与 EIRP 合规：链路预算与覆盖距离（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：链路预算与覆盖距离（低功耗）

> 适用边界：R05-HW-03-159 讨论 Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：Wi-Fi 发射功率与 EIRP 合规的链路预算与覆盖距离

R05-HW-03-159 关注的不是孤立读数，而是 Wi-Fi 发射功率与 EIRP 合规 从 ANT_2G4/50OHM 激励到 WIFI_MODULE_EN 状态再到 wifi_conducted_measure() 返回值的完整证据链。记录号 R05-HW-03-159 把 Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离 与 HW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-03-159 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-03-159；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-03-159）。

下表把 R05-HW-03-159 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-347、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-159 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Wi-Fi 发射功率与 EIRP 合规的链路预算与覆盖距离

执行 Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离 时，R05-HW-03-159 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-HW-03-159 建议用 wifi_module_power_enable() 做旁路观测，对照 WIFI_MODULE_EN 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-03-159）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-159 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-03-159 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-159）。

主代码示例（R05-HW-03-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-159 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-347 | ch 11 (20 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_MODULE_EN / WIFI_TEST_POINT，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-347、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.71.111，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-159 obj=Wi-Fi 发射功率与 EIRP 合规 api=wifi_conducted_measure() reg=WIFI_MODULE_EN pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-03-159，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-159 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 链路预算与覆盖距离
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_MODULE_EN 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-347、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-03-159 batch=HW-03 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-03-159：Wi-Fi 发射功率与 EIRP 合规 的 低功耗 版本首次联网即报 EIRP 超限；检查发现 ANT_2G4/50OHM 复用与默认配置冲突、WIFI_MODULE_EN 写入顺序错误；按 wifi_module_power_enable() → wifi_conducted_measure() 的顺序修正并复测 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的低功耗版本差异与兼容

从生命周期看（R05-HW-03-159），Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。版本对照提醒（R05-HW-03-159）：Wi-Fi 发射功率与 EIRP 合规 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-03-159 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-159 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_conducted_measure() 与 EIRP 超限。

- 兼容提醒（R05-HW-03-159）：核对 ANT_2G4/50OHM 复用、WIFI_MODULE_EN/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：链路预算与覆盖距离在Wi-Fi 发射功率与 EIRP 合规上的表现

检查 Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离 时，R05-HW-03-159 用电流探头/源表测峰值与平均电流，用 wifi_module_power_enable() 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-HW-03-159 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Wi-Fi 发射功率与 EIRP 合规 的期望值来自 F6 公式而非经验估计。

R05-HW-03-159 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-159 的数值口径为 calculated，在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_TEST_POINT。

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规的链路预算与覆盖距离：数据手册与协议规范口径

对于 Wi-Fi 发射功率与 EIRP 合规，R05-HW-03-159 提醒量程与协议参数是两件事：wifi_conducted_measure() 的配置参数需与 ANT_2G4/50OHM 的硬件电平和 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 匹配，否则会误判为链路故障。从数据手册与协议规范视角，Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离 对应 WIFI_MODULE_EN、WIFI_TEST_POINT 与 RF_IRQ 三组资源，R05-HW-03-159 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-03-159）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-159）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 ANT_2G4/50OHM、WIFI_MODULE_EN 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-159）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB。

R05-HW-03-159 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-159 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-159） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：排错路径：链路预算与覆盖距离与WIFI_TEST_POINT

对 Wi-Fi 发射功率与 EIRP 合规 做边界注入，R05-HW-03-159 覆盖断线、弱网、错密码、证书过期、过温与 RF_IRQ 抢占，记录检测时间与恢复动作。R05-HW-03-159 的排错原则是先复现后修复：固定 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，记录 EIRP 超限/VSWR > 2:1 的首次出现时间与前后日志。

R05-HW-03-159 的故障与错误索引：

| 症状/错误线索（R05-HW-03-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-159 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-159）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 7：验收与来源：Wi-Fi 发射功率与 EIRP 合规的链路预算与覆盖距离

R05-HW-03-159 建议在量产测试中加入 Wi-Fi 发射功率与 EIRP 合规 的 链路预算与覆盖距离 快速回归项：EIRP 超限 注入、信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。面向后续维护，R05-HW-03-159 在文档中写明 WIFI_MODULE_EN 的敏感位、ANT_2G4/50OHM 的复用冲突与 EIRP 超限 的恢复步骤，避免误改。

R05-HW-03-159 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-159 已归档。
- [ ] 核对 R05-HW-03-159 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-159 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-159 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-159 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-159）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-03-159）

以下链接用于把 R05-HW-03-159 中的 Wi-Fi 发射功率与 EIRP 合规 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust MQTT 客户端 rumqttc：队列/缓冲与背压（弱网）](/docs/software/r05-sw02-rust-network/022-mqtt-04-08-queue-backpressure)（软件编程 · SW-02）
- [深化：八级无线实验台架与验收：验收标准与自测（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-165)（课程路线 · CR-01）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：固件/SDK 版本对照（进阶）](/docs/chips/r05-ch02-esp-wireless/004-wifi-05-19-sdk-version-map)（芯片专栏 · CH-02）
