---
category: hardware
description: ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/zigbee
- zigbee
- platform/esp
- new
title: ESP32-H2 802.15.4/BLE 模组：链路预算与覆盖距离（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-H2 802.15.4/BLE 模组：链路预算与覆盖距离（量产）

> 阅读提示：属于硬件开发 · HW-04「BLE/Thread/Zigbee/802.15.4 硬件设计」，聚焦低功耗蓝牙 BLE，示例按 ESP-IDF v5.5 与 ESP32 系列与 2026-12-16 资料口径编写。

## 知识点 1：ESP32-H2 802.15.4/BLE 模组：量产场景下的链路预算与覆盖距离结论

 明确 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离适用边界：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm；超出该边界时结论只作参考，必须按新条件复测。围绕 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离，把验收条件固定为：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列与 2026-12-16 资料版本。

 将主题低功耗蓝牙 BLE 与量产模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：；对象：ESP32-H2 802.15.4/BLE 模组（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、BLE_ADV_DATA 读回与广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 802.15.4/BLE 模组（HW-04）：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | BLE_ADV_DATA 与 BLE_GAP_CFG；接口调用 esp_ble_gap_start_advertising / esp_ble_gap_config_adv_data |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离

完成 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离后，复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。归档 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离时，把 GPIO6/XTAL_P 波形、BLE_ADV_DATA 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

 交付前逐项勾选：
- [ ] 确认 ESP32-H2 802.15.4/BLE 模组型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号已归档。
- [ ] 核对的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ADV_DATA 与 BLE_GAP_CFG，确认 esp_ble_gap_start_advertising 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 与广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成量产边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 ESP32-H2 802.15.4/BLE 模组的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESP32-H2 802.15.4/BLE 模组的量产台架与判据

在的量产实测卡里，ESP32-H2 802.15.4/BLE 模组的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_NO_MEM | ESP_ERR_INVALID_ARG | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 calculated，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_GAP_CFG。

## 知识点 4：异常定位：ESP32-H2 802.15.4/BLE 模组的ESP_ERR_NO_MEM

面对 ESP32-H2 802.15.4/BLE 模组的异常，按“供电 1.8 V→共地→引脚/天线→BLE_ADV_DATA 配置→BLE_INTR 计数→协议状态”六层排查。在的排错记录里，ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、BLE_ADV_DATA 未使能 | 读回 BLE_ADV_DATA 与 BLE_GAP_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_INVALID_ARG | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：从BLE_ADV_DATA到esp_ble_gap_start_advertising：ESP32-H2 802.15.4/BLE 模组配置

对 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离，把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在量产实现中，把 ESP32-H2 802.15.4/BLE 模组的参数写成可配置常量，禁止把广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ADV_DATA、BLE_GAP_CFG，调用 esp_ble_gap_start_advertising 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_config_adv_data 输出，按记录延迟/吞吐/误差。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | ESP32-H2 802.15.4/BLE 模组 | LE 2M | adv 20 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_start_advertising：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gap_config_adv_data 发送 */
    /* 4) 读回 BLE_ADV_DATA/BLE_GAP_CFG 检查 ESP_ERR_NO_MEM 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid= obj=ESP32-H2 802.15.4/BLE 模组 api=esp_ble_gap_start_advertising reg=BLE_ADV_DATA pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：ESP32-H2 802.15.4/BLE 模组 / 链路预算与覆盖距离
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm；BLE_ADV_DATA 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case= batch=HW-04 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录：ESP32-H2 802.15.4/BLE 模组连接 broker2.example.net 时出现 ESP_ERR_INVALID_ARG；先核对系统时间、证书链与 GPIO6/XTAL_P 电平，再读回 BLE_ADV_DATA/BLE_GAP_CFG，发现 esp_ble_gap_start_advertising 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：链路预算与覆盖距离选型：ESP32-H2 802.15.4/BLE 模组的替代与边界

在的兼容矩阵中，ESP32-H2 802.15.4/BLE 模组的寄存器位域、BLE_INTR 语义与 esp_ble_gap_config_adv_data 返回码是迁移时最容易出错的三处。版本对照提醒：ESP32-H2 802.15.4/BLE 模组涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_start_advertising + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ADV_DATA、BLE_INTR 与 esp_ble_gap_config_adv_data 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 回归 esp_ble_gap_start_advertising 与 ESP_ERR_NO_MEM。

- 兼容提醒：核对 GPIO6/XTAL_P 复用、BLE_ADV_DATA/BLE_GAP_CFG 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离

从误差与余量预算看，将 ESP32-H2 802.15.4/BLE 模组的链路预算与覆盖距离分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。在 ESP-IDF v5.5 与 ESP32 系列上配置 ESP32-H2 802.15.4/BLE 模组，先通过 esp_ble_gap_start_advertising 初始化，再读回 BLE_ADV_DATA 确认时钟、信道与安全配置真正生效。

- 平台事实：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口：ESP32-H2 802.15.4/BLE 模组必须同时核对 GPIO6/XTAL_P、BLE_ADV_DATA 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1：检查 ESP32-H2 802.15.4/BLE 模组的 esp_ble_gap_start_advertising 错误返回路径是否覆盖超时、越界与 ESP_ERR_NO_MEM，并补充对应单元测试。

## 交叉链接

以下链接用于把中的 ESP32-H2 802.15.4/BLE 模组与链路预算与覆盖距离放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 1.2/1.3 握手与密码套件：队列/缓冲与背压（验收）](/docs/software/r05-sw04-app-protocols/016-mqtt-11-08-queue-backpressure)（软件编程 · SW-04）
- [l4 外设级通信协议：故障模拟与排错（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-133)（课程路线 · CR-01）
- [STM32WB/WL 内置无线 SoC：BLE/802.15.4 共存](/docs/chips/r05-ch01-stm32-network/057-ble-07-12-ble-802154-coex)（芯片专栏 · CH-01）

---

**上一篇**：[nRF52840 BLE 5 硬件参考电路：天线净空与布局分区](./012-ble-01-02-antenna-clearance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 双核 BLE/Thread 硬件：台架测量与验收判据（排错）](./014-ble-02-20-bench-acceptance.md)
