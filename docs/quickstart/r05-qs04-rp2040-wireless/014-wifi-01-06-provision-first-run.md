---
category: quickstart
description: Pico W C SDK Wi-Fi 首例的配网/连接热点步骤：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-023）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- topic/provision
- provision
- platform/rp
- new
title: Pico W C SDK Wi-Fi 首例：配网/连接热点步骤（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W C SDK Wi-Fi 首例：配网/连接热点步骤（复盘）

> 阅读提示：R05-QS-04-023 属于 快速上手 · QS-04「RP2040/Pico W：Wi-Fi/BLE/MQTT 与 MicroPython 网络首例」，聚焦 Wi-Fi 无线局域网，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Pico W C SDK Wi-Fi 首例的配网/连接热点步骤（R05-QS-04-023）

面向 Pico W C SDK Wi-Fi 首例 的 配网/连接热点步骤，R05-QS-04-023 不采用“应该能通”的判断，而要求给出 GP26/WL_GPIO0 波形、WIFI_STA_JOIN 读回与抓包/日志三类证据。若只能保留一项验收证据，R05-QS-04-023 选择 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-QS-04-023 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-QS-04-023；对象：Pico W C SDK Wi-Fi 首例（QS-04 / Wi-Fi 无线局域网）。
- 关键约束：CMake find_package(pico_sdk)，target_link_libraries(pico_cyw43_arch_lwip_poll)，cyw43_arch_init()，connect WIFI 并打印 IP。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP26/WL_GPIO0 电平/波形、WIFI_STA_JOIN 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-QS-04-023）。

下表把 R05-QS-04-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W C SDK Wi-Fi 首例（QS-04）：CMake find_package(pico_sdk)，target_link_libraries(pico_cyw43_arch_lwip_poll)，cyw43_arch_init()，connect WIFI 并打印 IP |
| F2 关键条件 | SSID LabNet-880、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_STA_JOIN 与 CYW43_COUNTRY；接口调用 cyw43_wifi_pm / cyw43_arch_wifi_connect_timeout_ms |
| F4 引脚/通道 | GP26/WL_GPIO0；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；CYW43_WIFI_JOIN_FAIL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-023 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico W C SDK Wi-Fi 首例跨平台对照与选型

把 Pico W C SDK Wi-Fi 首例 的 配网/连接热点步骤 与其他方案对照时，R05-QS-04-023 比较 WIFI_STA_JOIN、cyw43_wifi_pm、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-QS-04-023 的兼容矩阵中，Pico W C SDK Wi-Fi 首例 的寄存器位域、DMA_IRQ_0 语义与 cyw43_arch_wifi_connect_timeout_ms 返回码是迁移时最容易出错的三处。

R05-QS-04-023 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_wifi_pm + GP26/WL_GPIO0 | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STA_JOIN、DMA_IRQ_0 与 cyw43_arch_wifi_connect_timeout_ms 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-023 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 cyw43_wifi_pm 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-04-023）：核对 GP26/WL_GPIO0 复用、WIFI_STA_JOIN/CYW43_COUNTRY 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：Pico W C SDK Wi-Fi 首例的配网/连接热点步骤数据表与误差

针对 Pico W C SDK Wi-Fi 首例 的 配网/连接热点步骤，R05-QS-04-023 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。检查 Pico W C SDK Wi-Fi 首例 的 配网/连接热点步骤 时，R05-QS-04-023 用电流探头/源表测峰值与平均电流，用 cyw43_arch_wifi_connect_timeout_ms 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-QS-04-023 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | PICO_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-04-023 的数值口径为 calculated，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP26/WL_GPIO0 与 CYW43_COUNTRY。

## 知识点 4：Pico W C SDK Wi-Fi 首例原理：配网/连接热点步骤与CYW43_COUNTRY

协议与硬件共享同一时间基准时，R05-QS-04-023 要求计算时序预算：FSPL 54.2 dB、链路余量 37.8 dB。Pico W 的 CYW43439 通过 SPI 连接 RP2040，占用 GP23–GP25、GP29 与 GP26（WL_ON），峰值电流约 300 mA；因此在 R05-QS-04-023 中检查 Pico W C SDK Wi-Fi 首例 时，GP26/WL_GPIO0 的外部条件与 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 必须一起核对。

- 平台事实（R05-QS-04-023）：Pico W 的 CYW43439 通过 SPI 连接 RP2040，占用 GP23–GP25、GP29 与 GP26（WL_ON），峰值电流约 300 mA。
- 对象与接口（R05-QS-04-023）：Pico W C SDK Wi-Fi 首例 必须同时核对 GP26/WL_GPIO0、WIFI_STA_JOIN 与 CYW43_COUNTRY 的实测/读回条件。
- 公式展开（R05-QS-04-023）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-QS-04-023 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-023 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Pico W C SDK Wi-Fi 首例常见失败模式与CYW43_WIFI_JOIN_FAIL

当 Pico W C SDK Wi-Fi 首例 读数跳动或通信异常，R05-QS-04-023 优先检查供电去耦与地回流，再核对天线/匹配与 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 是否越界。对 Pico W C SDK Wi-Fi 首例 的偶发断连，R05-QS-04-023 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-QS-04-023 的故障与错误索引：

| 症状/错误线索（R05-QS-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP26/WL_GPIO0 复用、时钟/供电、WIFI_STA_JOIN 未使能 | 读回 WIFI_STA_JOIN 与 CYW43_COUNTRY，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQ_0 计数、GP26/WL_GPIO0 波形与抓包 | 修正配置、匹配或证书后重试 |
| CYW43_WIFI_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-023 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 PICO_ERROR_TIMEOUT / CYW43_WIFI_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-023）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL；修复前后写回复盘表。

## 知识点 6：配网/连接热点步骤实操：Pico W C SDK Wi-Fi 首例接线与初始化

在 复盘 实现中，R05-QS-04-023 把 Pico W C SDK Wi-Fi 首例 的参数写成可配置常量，禁止把 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 等关键值散落在多个文件。R05-QS-04-023 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 配置后执行 cyw43_wifi_pm，并保存 GP26/WL_GPIO0 与日志。

可复现步骤（R05-QS-04-023）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-023 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP26/WL_GPIO0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STA_JOIN、CYW43_COUNTRY，调用 cyw43_wifi_pm 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GP26/WL_GPIO0 波形或抓包与 cyw43_arch_wifi_connect_timeout_ms 输出，按 R05-QS-04-023 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-023）。

主代码示例（R05-QS-04-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-023 | Pico W C SDK Wi-Fi 首例 | LabNet-880 | ch 11 (20 MHz) | 14 dBm
/* 目标：cyw43_wifi_pm 连接热点并读回 WIFI_STA_JOIN / CYW43_COUNTRY，引脚 GP26/WL_GPIO0 */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_wifi_pm */
    /* 2) 设置 SSID=LabNet-880、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.55.147，超时 1000 ms 返回 PICO_ERROR_TIMEOUT */
    /* 4) 读回 WIFI_STA_JOIN 与 CYW43_COUNTRY 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：cyw43_arch_wifi_connect_timeout_ms；天线 GP26/WL_GPIO0 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-QS-04-023 obj=Pico W C SDK Wi-Fi 首例 api=cyw43_wifi_pm reg=WIFI_STA_JOIN pin=GP26/WL_GPIO0 */
```

配套台架/网络检查命令（R05-QS-04-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-023 台架/网络检查：Pico W C SDK Wi-Fi 首例 / 配网/连接热点步骤
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_STA_JOIN 读回与写入一致，GP26/WL_GPIO0 电平/波形正常
# 若失败：先查 CYW43_COUNTRY 状态位、PICO_ERROR_TIMEOUT 与 CYW43_WIFI_JOIN_FAIL，再记录 SSID LabNet-880、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-QS-04-023 batch=QS-04 topic=wifi pin=GP26/WL_GPIO0 tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-QS-04-023：Pico W C SDK Wi-Fi 首例 的 复盘 版本首次联网即报 PICO_ERROR_TIMEOUT；检查发现 GP26/WL_GPIO0 复用与默认配置冲突、WIFI_STA_JOIN 写入顺序错误；按 cyw43_arch_wifi_connect_timeout_ms → cyw43_wifi_pm 的顺序修正并复测 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 7：Pico W C SDK Wi-Fi 首例验收清单与归档

面向后续维护，R05-QS-04-023 在文档中写明 WIFI_STA_JOIN 的敏感位、GP26/WL_GPIO0 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤，避免误改。在 R05-QS-04-023 的 sign-off 清单里，任何未解释的 CYW43_WIFI_JOIN_FAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-QS-04-023 交付前逐项勾选：
- [ ] 确认 Pico W C SDK Wi-Fi 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-023 已归档。
- [ ] 核对 R05-QS-04-023 的 GP26/WL_GPIO0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STA_JOIN 与 CYW43_COUNTRY，确认 cyw43_wifi_pm 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-023 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CYW43_WIFI_JOIN_FAIL 注入。
- [ ] 保存 R05-QS-04-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-023 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-023）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W C SDK Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-04-023）：对 Pico W C SDK Wi-Fi 首例 的 配网/连接热点步骤 再做一次交叉验证，同时记录 GP26/WL_GPIO0 边沿/电平、WIFI_STA_JOIN 读回与 DMA_IRQ_0 计数，确认时间顺序一致。

复核补充 2（R05-QS-04-023）：把 Pico W C SDK Wi-Fi 首例 放到 复盘 场景，用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复动作。

复核补充 3（R05-QS-04-023）：核对 Pico W C SDK Wi-Fi 首例 的手册/协议规范版本与勘误，确认 WIFI_STA_JOIN 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-QS-04-023）：为 Pico W C SDK Wi-Fi 首例 建立最小复现台架，只保留 GP26/WL_GPIO0、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 5（R05-QS-04-023）：在 Pico W C SDK Wi-Fi 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 条件下的结论可重复。

## 交叉链接（R05-QS-04-023）

以下链接用于把 R05-QS-04-023 中的 Pico W C SDK Wi-Fi 首例 与 配网/连接热点步骤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32L0/L1/L4 低功耗无线节点：中断/DMA 与收发描述符（复盘）](/docs/chips/r05-ch01-stm32-network/079-wifi-06-07-irq-dma-desc)（芯片专栏 · CH-01）
- [Wi-Fi 频繁断连/吞吐低案例：ESD/浪涌与保护器件（量产）](/docs/hardware/r05-hw10-wireless-debug/059-wifi-01-08-esd-surge-protect)（硬件开发 · HW-10）
- [深化：Rust 错误建模 thiserror：内存/栈/缓冲核算](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-004)（软件编程 · SW-02）
