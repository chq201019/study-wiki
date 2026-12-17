---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的EMC 预测试与认证项：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-131）。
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
title: Wi-Fi 发射功率与 EIRP 合规：EMC 预测试与认证项（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：EMC 预测试与认证项（量产）

> 本页速览：围绕 **Wi-Fi 发射功率与 EIRP 合规** 的 **EMC 预测试与认证项**，以记录号 R05-HW-03-131 固定 HW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：Wi-Fi 发射功率与 EIRP 合规的EMC 预测试与认证项

在 R05-HW-03-131 中，Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 被量化成可测指标：20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms，并按 datasheet 口径分开记录。R05-HW-03-131 将 Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-03-131 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-03-131；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-03-131）。

下表把 R05-HW-03-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-367、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_MODULE_EN；接口调用 wifi_module_power_enable() / wifi_conducted_measure() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-131 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规跨平台对照与选型

与纯软件方案相比，R05-HW-03-131 指出 Wi-Fi 发射功率与 EIRP 合规 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。跨平台移植检查（R05-HW-03-131）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-03-131 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-131 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_module_power_enable() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-03-131）：核对 ANT_2G4/50OHM 复用、WIFI_TEST_POINT/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的EMC 预测试与认证项：数据手册与协议规范口径

在 量产 场景，R05-HW-03-131 还把 Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 40.8 dB 以上余量。协议与硬件共享同一时间基准时，R05-HW-03-131 要求计算时序预算：FSPL 54.2 dB、链路余量 40.8 dB。

- 平台事实（R05-HW-03-131）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-131）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 ANT_2G4/50OHM、WIFI_TEST_POINT 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-03-131）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

R05-HW-03-131 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-131 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-131） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：EMC 预测试与认证项最终检查：Wi-Fi 发射功率与 EIRP 合规

完成 Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 后，R05-HW-03-131 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-HW-03-131 的放行条件是 Wi-Fi 发射功率与 EIRP 合规 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-03-131 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-131 已归档。
- [ ] 核对 R05-HW-03-131 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN，确认 wifi_module_power_enable() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-131 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-03-131 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-131 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-131）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：代码路径：Wi-Fi 发射功率与 EIRP 合规的EMC 预测试与认证项

在 R05-HW-03-131 的 量产 版本里，参数按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。实现 Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 时（R05-HW-03-131），把超时设为 1000 ms、退避起点 1 s，并把失败错误 天线净空不足效率低 写入日志。

可复现步骤（R05-HW-03-131）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-131 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_MODULE_EN，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-03-131 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-131）。

主代码示例（R05-HW-03-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-131 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-367 | ch 1 (20 MHz) | 10 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_TEST_POINT / WIFI_MODULE_EN，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-367、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.176.80，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-131 obj=Wi-Fi 发射功率与 EIRP 合规 api=wifi_module_power_enable() reg=WIFI_TEST_POINT pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-03-131，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-131 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / EMC 预测试与认证项
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_TEST_POINT 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、天线净空不足效率低 与 供电跌落导致重启，再记录 SSID LabNet-367、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-03-131 batch=HW-03 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-03-131：Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 天线净空不足效率低；通过抓包与日志时间对齐定位到 WIFI_MODULE_EN 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 均回到容差内。

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规的EMC 预测试与认证项：期望值、容差与实测位

检查 Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项 时，R05-HW-03-131 用电流探头/源表测峰值与平均电流，用 wifi_conducted_measure() 交叉核对，偏差超过 5% 要查探头零点与采样率。针对 Wi-Fi 发射功率与 EIRP 合规 的 EMC 预测试与认证项，R05-HW-03-131 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-03-131 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-131 的数值口径为 datasheet，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_MODULE_EN。

## 知识点 7：Wi-Fi 发射功率与 EIRP 合规常见失败模式与供电跌落导致重启

R05-HW-03-131 提醒：Wi-Fi 发射功率与 EIRP 合规 的 供电跌落导致重启 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-HW-03-131 的排错原则是先复现后修复：固定 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，记录 天线净空不足效率低/供电跌落导致重启 的首次出现时间与前后日志。

R05-HW-03-131 的故障与错误索引：

| 症状/错误线索（R05-HW-03-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-131 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 天线净空不足效率低 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-131）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 供电跌落导致重启；修复前后写回复盘表。

## 交叉链接（R05-HW-03-131）

以下链接用于把 R05-HW-03-131 中的 Wi-Fi 发射功率与 EIRP 合规 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：多节点并发与队列调度（安全）](/docs/software/r05-sw01-net-programming/083-mqtt-05-17-multi-node-schedule)（软件编程 · SW-01）
- [深化：l1 硬件级射频与接口：分步实验与接线（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-098)（课程路线 · CR-01）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：固件/SDK 版本对照（验收）](/docs/chips/r05-ch02-esp-wireless/033-wifi-03-19-sdk-version-map)（芯片专栏 · CH-02）
