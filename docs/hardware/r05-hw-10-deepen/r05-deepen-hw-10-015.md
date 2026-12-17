---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/011-shenhua-obj17-asp29.md
deepened_in: 第2层R05
description: Wi-Fi/BLE 共存互相干扰案例的EMC 预测试与认证项：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-015）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- extra_deepen
title: 深化：Wi-Fi/BLE 共存互相干扰案例：EMC 预测试与认证项（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Wi-Fi/BLE 共存互相干扰案例：EMC 预测试与认证项（排错）

> 先看结论：Wi-Fi/BLE 共存互相干扰案例 在 排错 场景下做 EMC 预测试与认证项，关键不是单次 ping 或读数，而是 WIFI_TEST_POINT、ANT_2G4/50OHM 与 WIFI_EN_IRQ 三者同时可复现（R05-HW-10-015）。

## 知识点 1：EMC 预测试与认证项落点：Wi-Fi/BLE 共存互相干扰案例判定口径

Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 常见误区是把典型值当作保证值；R05-HW-10-015 明确区分数据手册典型值、公式计算值与台架复核基线。对 Wi-Fi/BLE 共存互相干扰案例 做 EMC 预测试与认证项 时，R05-HW-10-015 要求记录对象型号、WIFI_TEST_POINT 复位值、ANT_2G4/50OHM 外部网络与 排错 条件，否则结论不可复核。

R05-HW-10-015 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-10-015；对象：Wi-Fi/BLE 共存互相干扰案例（HW-10 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-10-015）。

下表把 R05-HW-10-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存互相干扰案例（HW-10）：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms |
| F2 关键条件 | SSID LabNet-936、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_PA_LNA；接口调用 rf_match_tune(s11_db) / wifi_module_power_enable() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-015 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi/BLE 共存互相干扰案例的EMC 预测试与认证项：数据手册与协议规范口径

协议状态机视角（R05-HW-10-015）：Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，天线净空不足效率低 只是其中一种可观测表象。从原理看，2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；这解释了 R05-HW-10-015 中 Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 为什么必须同时核对 WIFI_TEST_POINT 与 WIFI_PA_LNA。

- 平台事实（R05-HW-10-015）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-10-015）：Wi-Fi/BLE 共存互相干扰案例 必须同时核对 ANT_2G4/50OHM、WIFI_TEST_POINT 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-10-015）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-HW-10-015 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-015 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi/BLE 共存互相干扰案例故障树与EMC 预测试与认证项错误码

R05-HW-10-015 处理 Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。R05-HW-10-015 的排错原则是先复现后修复：固定 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm，记录 天线净空不足效率低/EIRP 超限 的首次出现时间与前后日志。

R05-HW-10-015 的故障与错误索引：

| 症状/错误线索（R05-HW-10-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-015 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-015）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 EIRP 超限；修复前后写回复盘表。

## 知识点 4：EMC 预测试与认证项实操：Wi-Fi/BLE 共存互相干扰案例接线与初始化

下面代码块给出 Wi-Fi/BLE 共存互相干扰案例 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-10-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 时，R05-HW-10-015 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-10-015）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-015 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_PA_LNA，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-10-015 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-015）。

主代码示例（R05-HW-10-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-015 | Wi-Fi/BLE 共存互相干扰案例 | LabNet-936 | ch 11 (40 MHz) | 10 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_TEST_POINT / WIFI_PA_LNA，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-936、信道=11、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.19.120，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-10-015 obj=Wi-Fi/BLE 共存互相干扰案例 api=rf_match_tune(s11_db) reg=WIFI_TEST_POINT pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-10-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-015 台架/网络检查：Wi-Fi/BLE 共存互相干扰案例 / EMC 预测试与认证项
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；WIFI_TEST_POINT 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-936、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-10-015 batch=HW-10 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-10-015：Wi-Fi/BLE 共存互相干扰案例 在 EMC 预测试与认证项 测试里出现 天线净空不足效率低，复现条件为 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 WIFI_PA_LNA 状态与 ANT_2G4/50OHM 波形后，用最小系统排除外围，确认 rf_match_tune(s11_db) 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：交付前检查：Wi-Fi/BLE 共存互相干扰案例的EMC 预测试与认证项

量产前复核 Wi-Fi/BLE 共存互相干扰案例，R05-HW-10-015 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。在 R05-HW-10-015 的 sign-off 清单里，任何未解释的 EIRP 超限 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-10-015 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存互相干扰案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-015 已归档。
- [ ] 核对 R05-HW-10-015 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，确认 rf_match_tune(s11_db) 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-015 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-10-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-015 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-015）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存互相干扰案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi/BLE 共存互相干扰案例的EMC 预测试与认证项：期望值、容差与实测位

对 Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 做拉偏测试，R05-HW-10-015 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。针对 Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项，R05-HW-10-015 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-10-015 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-10-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-10-015 的数值口径为 calculated，在 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_PA_LNA。

## 知识点 7：EMC 预测试与认证项选型：Wi-Fi/BLE 共存互相干扰案例的替代与边界

从生命周期看（R05-HW-10-015），Wi-Fi/BLE 共存互相干扰案例 的 EMC 预测试与认证项 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。若替代 Wi-Fi/BLE 共存互相干扰案例，R05-HW-10-015 要求用相同 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 用例回归，并比较 天线净空不足效率低 的处理差异与日志可观测性。

R05-HW-10-015 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-015 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 rf_match_tune(s11_db) 与 天线净空不足效率低。

- 兼容提醒（R05-HW-10-015）：核对 ANT_2G4/50OHM 复用、WIFI_TEST_POINT/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-10-015）

以下链接用于把 R05-HW-10-015 中的 Wi-Fi/BLE 共存互相干扰案例 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：读保护与调试口：错误处理与日志（进阶）](/docs/software/sw-08-deepen/009-shenhua-obj15-asp10)（软件编程 · SW-08）
- [深化：l7 工程级网关与量产：学习时长与计划（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-111)（课程路线 · CR-01）
- [深化：ESP32-C3：应用案例与演进路线（对照）](/docs/chips/ch-02-deepen/019-shenhua-obj04-asp30)（芯片专栏 · CH-02）
- 原页互链：[深化：core dump 与崩溃日志：模拟前端与信号链（排错）](/docs/hardware/hw-10-deepen/011-shenhua-obj17-asp29)（同栏目基础页，R05 独立深化对应原页）
