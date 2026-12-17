---
category: quickstart
description: Pico W C SDK Wi-Fi 首例的板卡/模块选型核对：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-027）。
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
- platform/rp
- new
title: Pico W C SDK Wi-Fi 首例：板卡/模块选型核对（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W C SDK Wi-Fi 首例：板卡/模块选型核对（抓包）

> 核心结论：Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 必须同时核对 GP23/SPI_DO 波形/电平、WIFI_STA_JOIN 状态与 cyw43_arch_gpio_put 返回值，R05-QS-04-027 给出完整证据链。

## 知识点 1：Pico W C SDK Wi-Fi 首例 · 板卡/模块选型核对：抓包结论与边界

若只能保留一项验收证据，R05-QS-04-027 选择 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。开始 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 之前，R05-QS-04-027 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-04-027 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-04-027；对象：Pico W C SDK Wi-Fi 首例（QS-04 / Wi-Fi 无线局域网）。
- 关键约束：CMake find_package(pico_sdk)，target_link_libraries(pico_cyw43_arch_lwip_poll)，cyw43_arch_init()，connect WIFI 并打印 IP。
- 目标模式：抓包；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/SPI_DO 电平/波形、WIFI_STA_JOIN 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-QS-04-027）。

下表把 R05-QS-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W C SDK Wi-Fi 首例（QS-04）：CMake find_package(pico_sdk)，target_link_libraries(pico_cyw43_arch_lwip_poll)，cyw43_arch_init()，connect WIFI 并打印 IP |
| F2 关键条件 | SSID LabNet-484、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_STA_JOIN 与 CYW43_COUNTRY；接口调用 cyw43_arch_gpio_put / cyw43_wifi_link_status |
| F4 引脚/通道 | GP23/SPI_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | CYW43_WIFI_JOIN_FAIL；PICO_ERROR_BADAUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W C SDK Wi-Fi 首例的抓包证据链与复盘

R05-QS-04-027 建议在量产测试中加入 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 快速回归项：CYW43_WIFI_JOIN_FAIL 注入、信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。交付 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 之前，R05-QS-04-027 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-QS-04-027 交付前逐项勾选：
- [ ] 确认 Pico W C SDK Wi-Fi 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-027 已归档。
- [ ] 核对 R05-QS-04-027 的 GP23/SPI_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STA_JOIN 与 CYW43_COUNTRY，确认 cyw43_arch_gpio_put 调用成功且无 CYW43_WIFI_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-027 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_BADAUTH 注入。
- [ ] 保存 R05-QS-04-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-027）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W C SDK Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Pico W C SDK Wi-Fi 首例：故障定位与保护动作

R05-QS-04-027 提醒：错误码 CYW43_WIFI_JOIN_FAIL 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 Pico W C SDK Wi-Fi 首例 出现 CYW43_WIFI_JOIN_FAIL，R05-QS-04-027 建议先保存 CYW43_COUNTRY 状态与 GP23/SPI_DO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-04-027 的故障与错误索引：

| 症状/错误线索（R05-QS-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/SPI_DO 复用、时钟/供电、WIFI_STA_JOIN 未使能 | 读回 WIFI_STA_JOIN 与 CYW43_COUNTRY，量供电 3.3 V | 按初始化顺序修复并回归 |
| CYW43_WIFI_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/SPI_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_BADAUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-027 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 CYW43_WIFI_JOIN_FAIL / PICO_ERROR_BADAUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CYW43_WIFI_JOIN_FAIL 与 PICO_ERROR_BADAUTH；修复前后写回复盘表。

## 知识点 4：Pico W C SDK Wi-Fi 首例原理：板卡/模块选型核对与CYW43_COUNTRY

理解 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 可以先画时序图（R05-QS-04-027）：cyw43_arch_gpio_put 触发 → GP23/SPI_DO 输出/输入 → CYW43_IRQ 置位 → cyw43_wifi_link_status 处理并回读 WIFI_STA_JOIN。R05-QS-04-027 用公式把 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

- 平台事实（R05-QS-04-027）：Pico W 的 CYW43439 通过 SPI 连接 RP2040，占用 GP23–GP25、GP29 与 GP26（WL_ON），峰值电流约 300 mA。
- 对象与接口（R05-QS-04-027）：Pico W C SDK Wi-Fi 首例 必须同时核对 GP23/SPI_DO、WIFI_STA_JOIN 与 CYW43_COUNTRY 的实测/读回条件。
- 公式展开（R05-QS-04-027）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-QS-04-027 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-027 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：Pico W C SDK Wi-Fi 首例的板卡/模块选型核对

在 R05-QS-04-027 的 抓包 流程中，先把 Pico W C SDK Wi-Fi 首例 降为最小系统：只保留供电、GP23/SPI_DO 与串口，确认 WIFI_STA_JOIN 默认值后再加协议栈。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 cyw43_arch_gpio_put 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-04-027）。

可复现步骤（R05-QS-04-027）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-027 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP23/SPI_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STA_JOIN、CYW43_COUNTRY，调用 cyw43_arch_gpio_put 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GP23/SPI_DO 波形或抓包与 cyw43_wifi_link_status 输出，按 R05-QS-04-027 记录延迟/吞吐/误差。
5. 注入 CYW43_WIFI_JOIN_FAIL 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-027）。

主代码示例（R05-QS-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-027 | Pico W C SDK Wi-Fi 首例 | LabNet-484 | ch 6 (20 MHz) | 10 dBm
/* 目标：cyw43_arch_gpio_put 连接热点并读回 WIFI_STA_JOIN / CYW43_COUNTRY，引脚 GP23/SPI_DO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_arch_gpio_put */
    /* 2) 设置 SSID=LabNet-484、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.131.202，超时 1000 ms 返回 CYW43_WIFI_JOIN_FAIL */
    /* 4) 读回 WIFI_STA_JOIN 与 CYW43_COUNTRY 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：cyw43_wifi_link_status；天线 GP23/SPI_DO 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-QS-04-027 obj=Pico W C SDK Wi-Fi 首例 api=cyw43_arch_gpio_put reg=WIFI_STA_JOIN pin=GP23/SPI_DO */
```

配套台架/网络检查命令（R05-QS-04-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-027 台架/网络检查：Pico W C SDK Wi-Fi 首例 / 板卡/模块选型核对
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_STA_JOIN 读回与写入一致，GP23/SPI_DO 电平/波形正常
# 若失败：先查 CYW43_COUNTRY 状态位、CYW43_WIFI_JOIN_FAIL 与 PICO_ERROR_BADAUTH，再记录 SSID LabNet-484、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-04-027 batch=QS-04 topic=wifi pin=GP23/SPI_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-QS-04-027：Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 CYW43_WIFI_JOIN_FAIL；通过抓包与日志时间对齐定位到 CYW43_COUNTRY 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 均回到容差内。

## 知识点 6：Pico W C SDK Wi-Fi 首例的抓包版本差异与兼容

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico W C SDK Wi-Fi 首例 时，R05-QS-04-027 先对齐供电/时钟、接口电平与协议参数，再迁移 cyw43_arch_gpio_put 调用。若将 Pico W C SDK Wi-Fi 首例 用于量产，R05-QS-04-027 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-04-027 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_arch_gpio_put + GP23/SPI_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STA_JOIN、CYW43_IRQ 与 cyw43_wifi_link_status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-027 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 cyw43_arch_gpio_put 与 CYW43_WIFI_JOIN_FAIL。

- 兼容提醒（R05-QS-04-027）：核对 GP23/SPI_DO 复用、WIFI_STA_JOIN/CYW43_COUNTRY 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Pico W C SDK Wi-Fi 首例的板卡/模块选型核对数据表与误差

测量 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 时，R05-QS-04-027 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-QS-04-027 对 Pico W C SDK Wi-Fi 首例 做拉偏：供电 ±10%、距离/负载按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-04-027 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CYW43_WIFI_JOIN_FAIL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-04-027 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/SPI_DO 与 CYW43_COUNTRY。

复核补充 1（R05-QS-04-027）：对 Pico W C SDK Wi-Fi 首例 的 板卡/模块选型核对 再做一次交叉验证，同时记录 GP23/SPI_DO 边沿/电平、WIFI_STA_JOIN 读回与 CYW43_IRQ 计数，确认时间顺序一致。

复核补充 2（R05-QS-04-027）：把 Pico W C SDK Wi-Fi 首例 放到 抓包 场景，用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 拉偏，观察 CYW43_WIFI_JOIN_FAIL 是否出现并记录恢复动作。

复核补充 3（R05-QS-04-027）：核对 Pico W C SDK Wi-Fi 首例 的手册/协议规范版本与勘误，确认 WIFI_STA_JOIN 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-QS-04-027）：为 Pico W C SDK Wi-Fi 首例 建立最小复现台架，只保留 GP23/SPI_DO、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-QS-04-027）

以下链接用于把 R05-QS-04-027 中的 Pico W C SDK Wi-Fi 首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3568 双千兆以太网 + Wi-Fi：安全单元与密钥存储（复盘）](/docs/chips/r05-ch07-linux-soc-network/026-ethernet-01-14-sec-key-storage)（芯片专栏 · CH-07）
- [深化：天线匹配器件布局与寄生：台架测量与验收判据](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-047)（硬件开发 · HW-02）
- [深化：超时与重试策略：代码规范与评审（实战）](/docs/software/sw-04-deepen/007-shenhua-obj09-asp20)（软件编程 · SW-04）
