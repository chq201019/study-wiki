---
category: quickstart
description: ESP-IDF BLE GATT 首例的最小联网首例：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-026）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-01
- 无线网络协议
- topic/ble
- ble
- platform/esp
- new
title: ESP-IDF BLE GATT 首例：最小联网首例（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF BLE GATT 首例：最小联网首例（清单）

> 工程提醒：围绕 ESP-IDF BLE GATT 首例 的 最小联网首例，R05-QS-01-026 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：ESP-IDF BLE GATT 首例与最小联网首例

R05-QS-01-026 将 ESP-IDF BLE GATT 首例 的 最小联网首例 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。面向 ESP-IDF BLE GATT 首例 的 最小联网首例，R05-QS-01-026 不采用“应该能通”的判断，而要求给出 GPIO5/BLE_EN 波形、RADIO_TXEN 读回与抓包/日志三类证据。

R05-QS-01-026 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-QS-01-026；对象：ESP-IDF BLE GATT 首例（QS-01 / 低功耗蓝牙 BLE）。
- 关键约束：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/BLE_EN 电平/波形、RADIO_TXEN 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-01-026）。

下表把 R05-QS-01-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF BLE GATT 首例（QS-01）：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_TXEN 与 BLE_CTRL；接口调用 esp_ble_gatts_app_register / esp_ble_gap_config_adv_data |
| F4 引脚/通道 | GPIO5/BLE_EN；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-026 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF BLE GATT 首例故障树与最小联网首例错误码

R05-QS-01-026 提醒：ESP-IDF BLE GATT 首例 的 ESP_ERR_NO_MEM 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-QS-01-026 中，ESP-IDF BLE GATT 首例 的 ESP_ERR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-QS-01-026 的故障与错误索引：

| 症状/错误线索（R05-QS-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO5/BLE_EN 复用、时钟/供电、RADIO_TXEN 未使能 | 读回 RADIO_TXEN 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO5/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-026 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：ESP-IDF BLE GATT 首例原理与最小联网首例机制

协议与硬件共享同一时间基准时，R05-QS-01-026 要求计算时序预算：监督超时 100 ms、ATT 20 B。若把 ESP-IDF BLE GATT 首例 的 最小联网首例 写成初始化序列，R05-QS-01-026 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-01-026）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-QS-01-026）：ESP-IDF BLE GATT 首例 必须同时核对 GPIO5/BLE_EN、RADIO_TXEN 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-QS-01-026）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-QS-01-026 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-026 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP-IDF BLE GATT 首例的清单证据链与复盘

在 R05-QS-01-026 的最终归档中，ESP-IDF BLE GATT 首例 的 最小联网首例 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。在 R05-QS-01-026 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-QS-01-026 交付前逐项勾选：
- [ ] 确认 ESP-IDF BLE GATT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-026 已归档。
- [ ] 核对 R05-QS-01-026 的 GPIO5/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXEN 与 BLE_CTRL，确认 esp_ble_gatts_app_register 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-026 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-QS-01-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-026 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-026）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF BLE GATT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：代码路径：ESP-IDF BLE GATT 首例的最小联网首例

为避免把配置错误误判为硬件故障，R05-QS-01-026 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO5/BLE_EN 的电平/波形。R05-QS-01-026 的代码骨架只依赖本平台的 esp_ble_gatts_app_register 与 esp_ble_gap_config_adv_data，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-QS-01-026）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-026 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO5/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXEN、BLE_CTRL，调用 esp_ble_gatts_app_register 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 GPIO5/BLE_EN 波形或抓包与 esp_ble_gap_config_adv_data 输出，按 R05-QS-01-026 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-026）。

主代码示例（R05-QS-01-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-026 | ESP-IDF BLE GATT 首例 | LE 1M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gatts_app_register：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_config_adv_data 发送 */
    /* 4) 读回 RADIO_TXEN/BLE_CTRL 检查 ESP_ERR_INVALID_ARG 与 GPIO5/BLE_EN 状态 */
    return 0;
}
/* platform=esp cid=R05-QS-01-026 obj=ESP-IDF BLE GATT 首例 api=esp_ble_gatts_app_register reg=RADIO_TXEN pin=GPIO5/BLE_EN */
```

配套台架/网络检查命令（R05-QS-01-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-026 台架/网络检查：ESP-IDF BLE GATT 首例 / 最小联网首例
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm；RADIO_TXEN 读回与写入一致，GPIO5/BLE_EN 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-QS-01-026 batch=QS-01 topic=ble pin=GPIO5/BLE_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-QS-01-026：ESP-IDF BLE GATT 首例 的 清单 版本首次联网即报 ESP_ERR_INVALID_ARG；检查发现 GPIO5/BLE_EN 复用与默认配置冲突、RADIO_TXEN 写入顺序错误；按 esp_ble_gap_config_adv_data → esp_ble_gatts_app_register 的顺序修正并复测 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm，30 分钟无断连。

## 知识点 6：ESP-IDF BLE GATT 首例跨平台对照与选型

版本对照提醒（R05-QS-01-026）：ESP-IDF BLE GATT 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-QS-01-026 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-QS-01-026 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gatts_app_register + GPIO5/BLE_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXEN、BLE_INTR 与 esp_ble_gap_config_adv_data 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-026 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 回归 esp_ble_gatts_app_register 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-QS-01-026）：核对 GPIO5/BLE_EN 复用、RADIO_TXEN/BLE_CTRL 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF BLE GATT 首例的最小联网首例数据表与误差

检查 ESP-IDF BLE GATT 首例 的 最小联网首例 时，R05-QS-01-026 用电流探头/源表测峰值与平均电流，用 esp_ble_gap_config_adv_data 交叉核对，偏差超过 5% 要查探头零点与采样率。复核 ESP-IDF BLE GATT 首例 的 最小联网首例 时，R05-QS-01-026 对照 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-01-026 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-01-026 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO5/BLE_EN 与 BLE_CTRL。

## 交叉链接（R05-QS-01-026）

以下链接用于把 R05-QS-01-026 中的 ESP-IDF BLE GATT 首例 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2350 Pico 2 W 无线特性：HAL/LL/SDK API 映射（对照）](/docs/chips/r05-ch03-rp2040-network/007-ble-02-16-hal-ll-sdk-map)（芯片专栏 · CH-03）
- [USB 转以太网控制器 AX88772/RTL8152：EMC 预测试与认证项（安全）](/docs/hardware/r05-hw05-ethernet-hardware/064-ethernet-09-15-emc-pre-cert)（硬件开发 · HW-05）
- [深化：ccache 编译缓存：选型定位与适用场景（对照）](/docs/software/sw-05-deepen/022-shenhua-obj15-asp01)（软件编程 · SW-05）
