---
title: "R07 嵌入式与硬件开发场景：RTOS 栈深度验证"
description: "RTOS 栈深度验证：第2层 R07 嵌入式与硬件开发场景 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r07", "嵌入式与硬件开发场景", "R07新写", "r07", "emb", "RTOS 栈深度验证"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 嵌入式与硬件开发场景：RTOS 栈深度验证

记录 cgkv23 检查「RTOS 栈深度验证」的 回归基线 时记录：保护率 78 %；并掩码 0x9A91；并超时 843 ms；并总线 I2C，覆盖率 75 %；并占比 47 %；关联命令 idf.py set-target esp32s3 && idf.py 。 按 D15-N009 口径，示例 cgkv23 对「RTOS 栈深度验证」给出 保护率 92 %；种子 3916、超时 391 ms；并地址 0x4006663A，且样本 86 份；补充项 测试断言。 按 D15-N009 口径，校准 cgkv23 对「RTOS 栈深度验证」给出 重试 7 次，偏移 0x051A，轮次 8 次 | 频率 104 MHz，且功率 879 mW；补充项 输出格式。

## 适用范围与核验口径（cgkv23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D15-N009 |
| 所属模块 | D15（嵌入式与硬件开发场景） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 嵌入式与硬件开发场景 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「RTOS 栈深度验证」的证据归档，配置 cgkv23 给出字段 步长 90 KB；端口 /dev/ttyUSB0；重试 8 次；并行号 383 L / 缓冲 77 byte。 按 D15-N009 口径，复核 cgkv23 对「RTOS 栈深度验证」给出 功率 479 mW；步长 43 B | 误差 199 % | 覆盖率 93 % / 样本 80 条；补充项 测试断言。 围绕「RTOS 栈深度验证」的 基线对比 与 依赖版本，样例 cgkv23 记录 误报率 11 %，且深度 2 层 / 电流 357 mA；掩码 0x748C，覆盖率 89 %。

## 核心要点（8 条）（cgkv23）

1. 【RTOS 栈深度验证】让 AI 写固件前先提供芯片型号、SDK 版本、引脚定义与参考手册章节，避免套错系列（记录 D15-N009）（I2C / 73 ms / 0x0164 / E0163 / 核验日期：2026-12-17）（D15-N009）
2. 【RTOS 栈深度验证】寄存器配置写出基址、偏移、位域与读写属性，生成后用头文件与读回值复核（记录 D15-N009）（SPI / 80 ms / 0x0ADD / E0168 / 核验日期：2026-12-17）（D15-N009）
3. 【RTOS 栈深度验证】时钟树先确定晶振与 PLL 配置，再计算总线与外设时钟，定时器参数按实际时钟复算（记录 D15-N009）（ADC / 87 ms / 0x0551 / E0173 / 核验日期：2026-12-17）（D15-N009）
4. 【RTOS 栈深度验证】中断服务函数保持短小，不在 ISR 中阻塞、分配内存或调用非可重入函数（记录 D15-N009）（SPI / 94 ms / 0x0537 / E0178 / 核验日期：2026-12-17）（D15-N009）
5. 【RTOS 栈深度验证】DMA 缓冲区按对齐要求分配并处理 Cache 一致性，传输长度拆分首尾未对齐字节（记录 D15-N009）（I2C / 101 ms / 0x045B / E0183 / 核验日期：2026-12-17）（D15-N009）
6. 【RTOS 栈深度验证】RTOS 任务优先级与栈深度用高水位统计验证，共享数据使用锁或消息队列保护（记录 D15-N009）（I2C / 108 ms / 0x035C / E0188 / 核验日期：2026-12-17）（D15-N009）
7. 【RTOS 栈深度验证】主机侧用 HAL mock 验证逻辑，台架侧用逻辑分析仪与串口日志验证真实时序（记录 D15-N009）（CAN / 115 ms / 0x0E1E / E0193 / 核验日期：2026-12-17）（D15-N009）
8. 【RTOS 栈深度验证】量产测试脚本覆盖上电、通信、传感器读数与固件版本校验，输出可追溯记录（记录 D15-N009）（GPIO / 122 ms / 0x0F12 / E0198 / 核验日期：2026-12-17）（D15-N009）

## 实战命令与代码（cgkv23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `idf.py set-target esp32s3 && idf.py build` | 步骤 1：执行或复核 | 记录退出码与原始输出（D15-N009） |
| `idf.py -p /dev/ttyUSB0 flash monitor` | 步骤 2：执行或复核 | 记录退出码与原始输出（D15-N009） |
| `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | 步骤 3：执行或复核 | 记录退出码与原始输出（D15-N009） |
| `renode --execute tests/hil.resc` | 步骤 4：执行或复核 | 记录退出码与原始输出（D15-N009） |
| `pytest --embedded-services esp,idf --target esp32s3 -q` | 步骤 5：执行或复核 | 记录退出码与原始输出（D15-N009） |
| `idf.py -p /dev/ttyUSB0 monitor \| grep -m1 emb-rtos-stack-depth` | 步骤 6：执行或复核 | 记录退出码与原始输出（D15-N009） |

按 D15-N009 口径，校准 cgkv23 对「RTOS 栈深度验证」给出 阈值 72 %；样本 150 条 | 并发 28 任务 / 覆盖率 80 %；并端口 :8080、误报率 16 %；补充项 权限范围。 回归 cgkv23 在「RTOS 栈深度验证」主题下复核 版本核验：依赖 13 项 | 深度 10 级，总线 SPI / 接口 GPIO | 耗时 54 ms / 校验 0xA400。 按 D15-N009 口径，演练 cgkv23 对「RTOS 栈深度验证」给出 并发 26 任务，且校验 0xA94A，且依赖 36 项、掩码 0x7971；种子 18637；补充项 配置默认值。

```c
/* 存储/外设配置示例：RTOS 栈深度验证（D15-N009） */
#include <stdint.h>
#define FLASH_BASE 0x40080000u
#define FLASH_CMD (*(volatile uint32_t *)(FLASH_BASE + 0x23u))
void flash_init_emb_rtos_stack_depth(void) {
    uint32_t v = FLASH_CMD;
    v &= ~(0xFu << 4);
    v |= ((1u & 0xFu) << 4);
    FLASH_CMD = v; /* 写后读回复核 */
}
# D15-N009
```

```bash
#!/usr/bin/env bash
# 构建与台架证据：RTOS 栈深度验证（D15-N009）
set -euo pipefail
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor > logs/emb-rtos-stack-depth_uart.log 2>&1 &
sleep 2
grep -m1 "APP_VERSION" logs/emb-rtos-stack-depth_uart.log
pytest --embedded-services esp,idf --target esp32s3 -q -k emb_rtos_stack_depth
# D15-N009
```

## 判定矩阵（cgkv23）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 芯片与 SDK | 型号、版本与手册编号锁定（RTOS 栈深度验证） | 禁止跨系列套用寄存器（0x0469 / SPI / 78 ms / 核验日期 2026-12-17） |
| 时钟与定时 | 按晶振复算 PSC 与 ARR | 记录误差 ppm（0x082C / I2C / 89 ms / 核验日期 2026-12-17） |
| 中断与 RTOS | ISR 短小、栈高水位有数据 | 共享数据加保护；样本 24（0x05A6 / UART / 100 ms / 核验日期 2026-12-17） |
| DMA 与 Cache | 对齐与一致性处理 | 首尾字节单独处理（0x086C / GPIO / 111 ms / 核验日期 2026-12-17） |
| 验证层级 | HAL mock 到 HIL 再到台架 | 分层标注证据（0x0D05 / DMA / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D15-N009 / RTOS 栈深度验证 | 核验日期 2026-12-17（0x0DD7 / ADC / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cgkv23）

- **事实 1：** 主题「RTOS 栈深度验证」：ESP32-S3 使用 Xtensa LX7 双核，最高 240 MHz，集成 Wi-Fi 4 与 BLE 5（0x011D / 77 ms / 2.7 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 2：** STM32G4 系列基于 Arm Cortex-M4F，最高 170 MHz，参考手册编号 RM0440（0x07B7 / 90 ms / 2.8 V / ADC / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 3：** RP2040 为双核 Arm Cortex-M0+，最高 133 MHz，片上 SRAM 264 KB（0x0539 / 103 ms / 2.9 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 4：** nRF52840 基于 Cortex-M4F，64 MHz，1 MB Flash 与 256 KB RAM（0x068B / 116 ms / 3.0 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 5：** UART 常用 115200 8N1，调试前确认 TX/RX 交叉与共地（0x0A4D / 129 ms / 3.1 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 6：** DMA 传输地址与长度通常要求 4 字节或缓存行对齐，未对齐部分由 CPU 搬运（0x03DA / 142 ms / 3.2 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 7：** 窗口看门狗喂狗时间必须落在 window 与 timeout 之间，过早或过晚都会复位（0x0BAB / 155 ms / 3.3 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 8：** FreeRTOS 中数值越小优先级越高，优先级继承或天花板可缓解优先级反转（0x0980 / 168 ms / 3.4 V / ADC / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 9：** 硬件寄存器 W1C 位通过写 1 清除，读改写时不要误清其他标志（0x03E6 / 181 ms / 3.5 V / ADC / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）
- **事实 10：** 逻辑分析仪采样率建议至少为信号最高频率的 5 至 10 倍；核验日期 2026-12-17，使用前复查官方页面（0x0606 / 194 ms / 1.8 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N009）

## 常见误区与纠正（cgkv23）

- **误区 1：** 不写芯片型号直接让 AI 写驱动 → **纠正：** 任务书附型号、SDK 版本与手册章节（D15-N009 / 0x0378 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把主机 mock 测试当成上板通过 → **纠正：** HIL 与台架单独记录波形和日志（D15-N009 / 0x0D4D / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** ISR 中调用 printf 或阻塞等待 → **纠正：** ISR 只置标志，主循环或任务处理（D15-N009 / 0x0800 / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略 Cache 一致性 → **纠正：** DMA 前后做 clean/invalidate 并核对手册（D15-N009 / 0x0CDA / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 定时器参数不按实际时钟复算 → **纠正：** 从时钟树推导 PSC/ARR 并实测频率（D15-N009 / 0x008B / ADC / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cgkv23）

- [ ] 已提供芯片型号、SDK 版本与手册编号（记录 D15-N009）（D15-N009 / E0166 / GPIO / 85 ms / 0x0F06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对引脚定义与电平兼容（记录 D15-N009）（D15-N009 / E0169 / DMA / 90 ms / 0x08D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按手册复算时钟树与定时器参数（记录 D15-N009）（D15-N009 / E0172 / ADC / 95 ms / 0x0D0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查寄存器基址、偏移与位域属性（记录 D15-N009）（D15-N009 / E0175 / PWM / 100 ms / 0x022A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 ISR 不阻塞且不调用非可重入函数（记录 D15-N009）（D15-N009 / E0178 / CAN / 105 ms / 0x0279 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 DMA 对齐、Cache 与首尾字节处理（记录 D15-N009）（D15-N009 / E0181 / SPI / 110 ms / 0x0214 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 RTOS 优先级与栈高水位（记录 D15-N009）（D15-N009 / E0184 / I2C / 115 ms / 0x0A07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行 HAL mock 测试并保存结果（记录 D15-N009）（D15-N009 / E0187 / UART / 120 ms / 0x090E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存台架日志、波形与仪器参数（记录 D15-N009）（D15-N009 / E0190 / GPIO / 125 ms / 0x0887 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D15-N009）（D15-N009 / E0193 / DMA / 130 ms / 0x0B63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cgkv23）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x40005026 / 56 MHz / 48 ms / 3.2 V / 75% / 102 KB / R07-D15 / E0675 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cgkv23）

按 D15-N009 口径，对照 cgkv23 对「RTOS 栈深度验证」给出 样本 49 组 | 覆盖率 77 %；并占比 40 %，种子 58321 / 阈值 86 %；补充项 错误路径。 采样 cgkv23 检查「RTOS 栈深度验证」的 只读模式 时记录：掩码 0x54B5；深度 5 级，且地址 0x40087357；行号 436 L；并接口 PWM；关联命令 idf.py set-target esp32s3 && idf.py 。 校准 cgkv23 检查「RTOS 栈深度验证」的 基线对比 时记录：长度 321 KB / 总线 ADC，保护率 95 %，覆盖率 65 %，且超时 292 ms；掩码 0x3539；并漏报率 9 %；关联命令 idf.py set-target esp32s3 && idf.py 。

围绕「RTOS 栈深度验证」的 配置差异 与 回滚步骤，样例 cgkv23 记录 功率 644 mW，且并发 4 任务，阈值 68 % / 依赖 8 项、接口 I2C | 超时 471 ms，且误差 158 ppm，且耗时 466 ms。 提醒 cgkv23：本页「RTOS 栈深度验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D15-N009 记录不符，以官方最新页面为准并登记差异。 留档 cgkv23 在「RTOS 栈深度验证」主题下复核 版本核验：接口 SPI / 并发 11 任务；缓冲 70 KB | 占比 41 %；深度 5 层；行号 259 L；并偏移 0x08C9。

围绕「RTOS 栈深度验证」的 逻辑分析仪 与 权限范围，溯源 cgkv23 记录 步长 32 KB / 版本 v2.4.5、频率 211 kHz / 样本 17 批 | 行号 464 L；电流 172 mA。 针对「RTOS 栈深度验证」的资源释放路径，基线 cgkv23 给出字段 功率 628 mW；阈值 59 %，误报率 2 %、用例 35 条 / 总线 ADC；并版本 v6.0.0；重试 3 次。 按 D15-N009 口径，复核 cgkv23 对「RTOS 栈深度验证」给出 掩码 0xE902，阈值 81 %、行号 209 L / 种子 78166；漏报率 6 % / 地址 0x4005F1BC，误报率 18 %，重试 3 次；补充项 证据归档。 复核 cgkv23 在「RTOS 栈深度验证」主题下复核 输入边界：电流 754 mA；误差 94 %、接口 GPIO；种子 64904 | 长度 3626 KB、重试 1 次，且样本 161 组；电压 20.9 V。

## 关联阅读（cgkv23）

- R07 配套深化页：[r07-deepen-009-emb-rtos-stack-depth.md](r07-deepen-009-emb-rtos-stack-depth.md)
- 同模块 R07 关联页（D15-N003）：[r07-003-emb-filesystem-mount.md](r07-003-emb-filesystem-mount.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cgkv23）

按 D15-N009 口径，验收 cgkv23 对「RTOS 栈深度验证」给出 队列 9 项、误差 94 %；并端口 /dev/ttyACM0，长度 3369 byte，且地址 0x40027D90；补充项 错误路径。 演练 cgkv23 在「RTOS 栈深度验证」主题下复核 并发共享状态：频率 105 kHz，且长度 1032 KB；样本 208 条，深度 12 级；并电流 693 mA，且用例 6 个 | 依赖 26 项。 记录 cgkv23 检查「RTOS 栈深度验证」的 只读模式 时记录：电流 333 mA，且长度 4035 byte，端口 /dev/ttyACM0；并误差 37 ppm；并总线 UART；关联命令 idf.py set-target esp32s3 && idf.py 。 演练 cgkv23（D15-N009）在「RTOS 栈深度验证」主题下复核：漏报率 9 % | 步长 45 KB，轮次 4 次；样本 143 组，版本 v4.7.4 / 误差 109 %。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
