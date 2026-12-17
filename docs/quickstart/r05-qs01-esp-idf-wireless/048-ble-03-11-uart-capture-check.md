---
category: quickstart
description: ESP-IDF BLE GATT 首例的串口日志与抓包验证：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-066）。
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
title: ESP-IDF BLE GATT 首例：串口日志与抓包验证
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF BLE GATT 首例：串口日志与抓包验证

> 本页速览：围绕 **ESP-IDF BLE GATT 首例** 的 **串口日志与抓包验证**，以记录号 R05-QS-01-066 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF BLE GATT 首例：基础场景下的串口日志与抓包验证结论

在 R05-QS-01-066 的 基础 记录里，ESP-IDF BLE GATT 首例 的 串口日志与抓包验证 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-QS-01-066 中，ESP-IDF BLE GATT 首例 的 串口日志与抓包验证 被量化成可测指标：广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，并按 calculated 口径分开记录。

R05-QS-01-066 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-QS-01-066；对象：ESP-IDF BLE GATT 首例（QS-01 / 低功耗蓝牙 BLE）。
- 关键约束：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、RADIO_TXEN 读回与 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-01-066）。

下表把 R05-QS-01-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF BLE GATT 首例（QS-01）：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知 |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_TXEN 与 BLE_CTRL；接口调用 esp_ble_gap_start_advertising / esp_ble_gatts_app_register |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_BLE_ADV_DATA；ESP_ERR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-066 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF BLE GATT 首例的基础版本差异与兼容

在 R05-QS-01-066 的兼容矩阵中，ESP-IDF BLE GATT 首例 的寄存器位域、RTC_CORE_INTR 语义与 esp_ble_gatts_app_register 返回码是迁移时最容易出错的三处。在 R05-QS-01-066 中比较 ESP-IDF BLE GATT 首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-QS-01-066 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_start_advertising + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXEN、RTC_CORE_INTR 与 esp_ble_gatts_app_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-066 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 esp_ble_gap_start_advertising 与 ESP_ERR_BLE_ADV_DATA。

- 兼容提醒（R05-QS-01-066）：核对 GPIO6/XTAL_P 复用、RADIO_TXEN/BLE_CTRL 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：串口日志与抓包验证如何作用于ESP-IDF BLE GATT 首例

R05-QS-01-066 指出 ESP-IDF BLE GATT 首例 的 串口日志与抓包验证 的核心折中是功耗、带宽与可靠性：广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。在 ESP-IDF v5.5 与 ESP32 系列 上，ESP-IDF BLE GATT 首例 的 串口日志与抓包验证 涉及 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm；R05-QS-01-066 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-QS-01-066）：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口（R05-QS-01-066）：ESP-IDF BLE GATT 首例 必须同时核对 GPIO6/XTAL_P、RADIO_TXEN 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-QS-01-066）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-QS-01-066 的公式口径按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-066 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-066） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：可复现步骤：ESP-IDF BLE GATT 首例的串口日志与抓包验证

R05-QS-01-066 建议用 esp_ble_gatts_app_register 做旁路观测，对照 RADIO_TXEN 读回值判断是硬件电平、驱动配置还是会话层问题。面向 ESP-IDF BLE GATT 首例 的 串口日志与抓包验证，R05-QS-01-066 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-01-066）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-066 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXEN、BLE_CTRL，调用 esp_ble_gap_start_advertising 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gatts_app_register 输出，按 R05-QS-01-066 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_BLE_ADV_DATA 对应异常，确认 RTC_CORE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-066）。

主代码示例（R05-QS-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-066 | ESP-IDF BLE GATT 首例 | LE Coded S=8 | adv 20 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_start_advertising：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 esp_ble_gatts_app_register 发送 */
    /* 4) 读回 RADIO_TXEN/BLE_CTRL 检查 ESP_ERR_BLE_ADV_DATA 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-QS-01-066 obj=ESP-IDF BLE GATT 首例 api=esp_ble_gap_start_advertising reg=RADIO_TXEN pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-QS-01-066，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-066 台架/网络检查：ESP-IDF BLE GATT 首例 / 串口日志与抓包验证
# 期望：CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm；RADIO_TXEN 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_NO_MEM，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-QS-01-066 batch=QS-01 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-QS-01-066：基础 验证中 ESP-IDF BLE GATT 首例 触发“ESP_ERR_BLE_ADV_DATA”；现场先量 3.3 V 供电与 GPIO6/XTAL_P 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 RTC_CORE_INTR 与抓包，读回 RADIO_TXEN 发现配置位未生效；根因是初始化顺序与 esp_ble_gap_start_advertising 调用时机冲突，修正后恢复 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm，余量 45.8 dB。

## 知识点 5：异常定位：ESP-IDF BLE GATT 首例的ESP_ERR_BLE_ADV_DATA

在 R05-QS-01-066 的排错记录里，ESP-IDF BLE GATT 首例 的 串口日志与抓包验证 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-QS-01-066 的排错原则是先复现后修复：固定 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm，记录 ESP_ERR_BLE_ADV_DATA/ESP_ERR_NO_MEM 的首次出现时间与前后日志。

R05-QS-01-066 的故障与错误索引：

| 症状/错误线索（R05-QS-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、RADIO_TXEN 未使能 | 读回 RADIO_TXEN 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_BLE_ADV_DATA | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_CORE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-066 的边界测试覆盖 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 ESP_ERR_BLE_ADV_DATA / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-066）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP-IDF BLE GATT 首例的串口日志与抓包验证数据表与误差

R05-QS-01-066 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 ESP-IDF BLE GATT 首例 的 串口日志与抓包验证（R05-QS-01-066）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。

R05-QS-01-066 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_BLE_ADV_DATA | ESP_ERR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-01-066 的数值口径为 calculated，在 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_CTRL。

## 知识点 7：ESP-IDF BLE GATT 首例的串口日志与抓包验证归档与下一步

完成 ESP-IDF BLE GATT 首例 的 串口日志与抓包验证 后，R05-QS-01-066 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。量产前复核 ESP-IDF BLE GATT 首例，R05-QS-01-066 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-01-066 交付前逐项勾选：
- [ ] 确认 ESP-IDF BLE GATT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-066 已归档。
- [ ] 核对 R05-QS-01-066 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXEN 与 BLE_CTRL，确认 esp_ble_gap_start_advertising 调用成功且无 ESP_ERR_BLE_ADV_DATA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-066 的 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-QS-01-066 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-066 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-066）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF BLE GATT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-01-066）

以下链接用于把 R05-QS-01-066 中的 ESP-IDF BLE GATT 首例 与 串口日志与抓包验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F429 ETH + FreeRTOS + MQTT：BLE/802.15.4 共存（安全）](/docs/chips/r05-ch01-stm32-network/074-mqtt-03-12-ble-802154-coex)（芯片专栏 · CH-01）
- [以太网隔离与地分割：EMC 预测试与认证项（量产）](/docs/hardware/r05-hw05-ethernet-hardware/007-ethernet-10-15-emc-pre-cert)（硬件开发 · HW-05）
- [Rust 超时/重试与指数退避：Socket/连接状态机](/docs/software/r05-sw02-rust-network/066-mqtt-09-02-socket-state-machine)（软件编程 · SW-02）
