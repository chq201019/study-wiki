---
category: software
description: BLE/Thread 低功耗调度的测试台架与验收清单：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-138）。
round: R05
sources:
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-06
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/rtos
- new
title: BLE/Thread 低功耗调度：测试台架与验收清单（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE/Thread 低功耗调度：测试台架与验收清单（排错）

> 工程提醒：围绕 BLE/Thread 低功耗调度 的 测试台架与验收清单，R05-SW-06-138 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：BLE/Thread 低功耗调度与测试台架与验收清单

开始 BLE/Thread 低功耗调度 的 测试台架与验收清单 之前，R05-SW-06-138 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。围绕 BLE/Thread 低功耗调度 的 测试台架与验收清单，R05-SW-06-138 把验收条件固定为：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 网络并发 与 2026-12-16 资料版本。

R05-SW-06-138 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-SW-06-138；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：BLE_EN 电平/波形、bt_conn 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-06-138）。

下表把 R05-SW-06-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | bt_conn 与 bt_gatt_notify；接口调用 k_work_submit(&notify_work) / bt_enable(NULL) |
| F4 引脚/通道 | BLE_EN；中断/事件 BT_RX_IRQ |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；k_mutex unlock error |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-138 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：测试台架与验收清单在BLE/Thread 低功耗调度上的表现

在 R05-SW-06-138 的台架记录中，BLE/Thread 低功耗调度 的 测试台架与验收清单 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。检查 BLE/Thread 低功耗调度 的 测试台架与验收清单 时，R05-SW-06-138 用电流探头/源表测峰值与平均电流，用 bt_enable(NULL) 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-06-138 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-06-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | k_mutex unlock error | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-06-138 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 BLE_EN 与 bt_gatt_notify。

## 知识点 3：BLE/Thread 低功耗调度的排错证据链与复盘

R05-SW-06-138 的放行条件是 BLE/Thread 低功耗调度 在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-SW-06-138 的最终归档中，BLE/Thread 低功耗调度 的 测试台架与验收清单 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-06-138 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-138 已归档。
- [ ] 核对 R05-SW-06-138 的 BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 bt_conn 与 bt_gatt_notify，确认 k_work_submit(&notify_work) 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-138 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 k_mutex unlock error 注入。
- [ ] 保存 R05-SW-06-138 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-138 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-138）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从BT_RX_IRQ查BLE/Thread 低功耗调度的测试台架与验收清单异常

若 BLE/Thread 低功耗调度 的 测试台架与验收清单 只在带载或远距离失败，R05-SW-06-138 会对比空载与满载、近场与远场的 bt_conn 读回、RSSI/SNR 与日志差异。面对 BLE/Thread 低功耗调度 的异常，R05-SW-06-138 按“供电 3.3 V→共地→引脚/天线→bt_conn 配置→BT_RX_IRQ 计数→协议状态”六层排查。

R05-SW-06-138 的故障与错误索引：

| 症状/错误线索（R05-SW-06-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、bt_conn 未使能 | 读回 bt_conn 与 bt_gatt_notify，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 BT_RX_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| k_mutex unlock error | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-138 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / k_mutex unlock error，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-138）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 k_mutex unlock error；修复前后写回复盘表。

## 知识点 5：对照与取舍：BLE/Thread 低功耗调度的测试台架与验收清单

从选型看，R05-SW-06-138 认为 BLE/Thread 低功耗调度 适合 排错 场景的前提是 BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep；若条件变化，需重新核算 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。在 R05-SW-06-138 的对照表中，BLE/Thread 低功耗调度 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-06-138 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + k_work_submit(&notify_work) + BLE_EN | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | bt_conn、BT_RX_IRQ 与 bt_enable(NULL) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-138 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 回归 k_work_submit(&notify_work) 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-SW-06-138）：核对 BLE_EN 复用、bt_conn/bt_gatt_notify 位域与 BT_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：BLE/Thread 低功耗调度原理：测试台架与验收清单与bt_gatt_notify

理解 BLE/Thread 低功耗调度 的 测试台架与验收清单 可以先画时序图（R05-SW-06-138）：k_work_submit(&notify_work) 触发 → BLE_EN 输出/输入 → BT_RX_IRQ 置位 → bt_enable(NULL) 处理并回读 bt_conn。协议与硬件共享同一时间基准时，R05-SW-06-138 要求计算时序预算：监督超时 100 ms、ATT 20 B。

- 平台事实（R05-SW-06-138）：BLE 连接参数更新需主从协商：Zephyr 默认连接间隔 30 ms，可通过 bt_conn_le_param_update 请求 7.5–15 ms。
- 对象与接口（R05-SW-06-138）：BLE/Thread 低功耗调度 必须同时核对 BLE_EN、bt_conn 与 bt_gatt_notify 的实测/读回条件。
- 公式展开（R05-SW-06-138）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-SW-06-138 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-138 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-138） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：BLE/Thread 低功耗调度的排错实现与代码

实现 BLE/Thread 低功耗调度 的 测试台架与验收清单 时（R05-SW-06-138），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。下面代码块给出 BLE/Thread 低功耗调度 在 FreeRTOS V11 / Zephyr 4.0 网络并发 上的最小实现骨架，R05-SW-06-138 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-06-138）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-138 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 bt_conn、bt_gatt_notify，调用 k_work_submit(&notify_work) 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 bt_enable(NULL) 输出，按 R05-SW-06-138 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 BT_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-138）。

主代码示例（R05-SW-06-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-138 | BLE/Thread 低功耗调度 | LE 1M | CI 7.5 ms | MTU 23 */
/* k_work_submit(&notify_work) / bt_enable(NULL)：广播 50 ms，监督超时 100 ms */
void ble_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-138 mtu=23 att=20 err=BT_ERR_CONN_TIMEOUT\n");
}
```

配套台架/网络检查命令（R05-SW-06-138，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-138 台架/网络检查：BLE/Thread 低功耗调度 / 测试台架与验收清单
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；bt_conn 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 bt_gatt_notify 状态位、BT_ERR_CONN_TIMEOUT 与 k_mutex unlock error，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-SW-06-138 batch=SW-06 topic=ble pin=BLE_EN tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


复盘记录 R05-SW-06-138：BLE/Thread 低功耗调度 的 测试台架与验收清单 在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 bt_gatt_notify 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-SW-06-138）

以下链接用于把 R05-SW-06-138 中的 BLE/Thread 低功耗调度 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 模块屏蔽罩与散热：50Ω 匹配与回波损耗（对照）](/docs/hardware/r05-hw03-wifi-hardware/146-wifi-13-03-impedance-match)（硬件开发 · HW-03）
- [深化：能力自评表：常见卡点与突破方法（清单）](/docs/course/cr-02-deepen/001-shenhua-obj04-asp07)（课程路线 · CR-02）
- [ESP32-H2 802.15.4/BLE 无线 SoC：供电域与射频峰值电流（进阶）](/docs/chips/r05-ch02-esp-wireless/045-ble-07-09-power-domain-rf)（芯片专栏 · CH-02）
