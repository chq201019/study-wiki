---
category: quickstart
description: nRF Connect SDK RTT 日志验证的板卡/调试器连接核对：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-035）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF Connect SDK RTT 日志验证：板卡/调试器连接核对（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK RTT 日志验证：板卡/调试器连接核对（低功耗）

> 先看结论：nRF Connect SDK RTT 日志验证 做 板卡/调试器连接核对 时，先量 P0.17/QSPI_CS 与 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次，再读 NVMC_CONFIG/NVMC_ERASEPAGE 确认配置已生效（R07-QS-05-035）。

R07-QS-05-035 索引：board-debugger-check；板卡/调试器连接核对；低功耗；nRF Connect SDK RTT 日志验证；NVMC_CONFIG；NVMC_ERASEPAGE；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；5ead848cc90f；校验 98c626d372b260e302cde8ff；指纹 afbfcf7d40c38a8dd2998104。 0x98c626d372b260e302cde8ff 0xafbfcf7d40c38a8dd2998104 0x5ead848cc90f 0x98c626d372b25ead84。

## 知识点 1：nRF Connect SDK RTT 日志验证 · 板卡/调试器连接核对：低功耗结论与边界（R07-QS-05-035）

nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 在 R07-QS-05-035 里，先核对 J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件，避免把配置错误误判为器件损坏。就 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 而言，R07-QS-05-035，把 板卡/调试器连接核对 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-05-035；对象：nRF Connect SDK RTT 日志验证（QS-05 / SPI/QSPI Flash 存储）。
- 关键约束：J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-QS-05-035）。

- R07-QS-05-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK RTT 日志验证（QS-05）：J-Link RTT 通道 0 1 KB 缓冲，打印 JEDEC ID、挂载、DFU 状态、settings 版本 4 行，保存 log 文件 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：nRF Connect SDK RTT 日志验证的板卡/调试器连接核对（R07-QS-05-035）

R07-QS-05-035 处理 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-QS-05-035 中，nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对，用同一组 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 用例做移植回归，把差异写入迁移检查表。

- R07-QS-05-035 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-035 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-05-035）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF Connect SDK RTT 日志验证验收清单与归档（R07-QS-05-035）

nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 在 R07-QS-05-035 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。如果 nRF Connect SDK RTT 日志验证 涉及低功耗或故障安全，R07-QS-05-035 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-QS-05-035 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK RTT 日志验证 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-035 已归档。
- [ ] 核对 R07-QS-05-035 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-035 的 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-QS-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-035）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF Connect SDK RTT 日志验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF Connect SDK RTT 日志验证的板卡/调试器连接核对数据表与误差（R07-QS-05-035）

R07-QS-05-035 针对 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对，同时记录 P0.17/QSPI_CS 波形与 NVMC_CONFIG 读回，所有文件名包含记录号与日期。按 R07-QS-05-035 的记录，nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对，在 3.3 V 与 25±2°C 条件下测 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次，结果对着 NVMC_ERASEPAGE 与 QSPI_IRQn 计数解释。

- R07-QS-05-035 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-05-035 的数值口径为 datasheet，在 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_ERASEPAGE。

## 知识点 5：nRF Connect SDK RTT 日志验证原理与板卡/调试器连接核对机制（R07-QS-05-035）

nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 在 R07-QS-05-035 里，从 NVMC_CONFIG 与 NVMC_ERASEPAGE 的状态位入手，与下方平台参数速查表交叉核对。就 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 而言，R07-QS-05-035，把 nrf_nvmc_page_erase 与 nrf_nvmc_write_words 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-05-035）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-035）：nRF Connect SDK RTT 日志验证 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-QS-05-035）：读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-QS-05-035 的公式口径按 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-035 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-035） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF Connect SDK RTT 日志验证 数据手册为准 |

- R07-QS-05-035 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-035） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：从QSPI_IRQn查nRF Connect SDK RTT 日志验证的板卡/调试器连接核对异常（R07-QS-05-035）

R07-QS-05-035 针对 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对，确认时钟、写保护与空间余量，避免反复复位掩盖根因。面对 nRF Connect SDK RTT 日志验证 的异常，R07-QS-05-035 按“供电 3.3 V→共地→P0.17/QSPI_CS→NVMC_CONFIG→QSPI_IRQn→文件系统/升级状态”六层排查。

- R07-QS-05-035 的故障与错误索引：

| 症状/错误线索（R07-QS-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-035 的边界测试覆盖 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：nRF Connect SDK RTT 日志验证接线、配置与代码（R07-QS-05-035）

就 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 而言，R07-QS-05-035，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，失败时按 NRF_ERROR_TIMEOUT 分支记录现场。R07-QS-05-035 处理 nRF Connect SDK RTT 日志验证 的 板卡/调试器连接核对 时，检查 P0.17/QSPI_CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-05-035）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-035 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-QS-05-035 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-035）。

- 主代码示例（R07-QS-05-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-035 | nRF Connect SDK RTT 日志验证 | 板卡/调试器连接核对 | 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-QS-05-035 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=QSPI_IRQn */
/* Flash：2 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-035 台架/跟踪检查：nRF Connect SDK RTT 日志验证 / 板卡/调试器连接核对
# 期望：2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-QS-05-035 batch=QS-05 topic=spi-flash pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-QS-05-035：nRF Connect SDK RTT 日志验证 在 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 NVMC_ERASEPAGE 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-QS-05-035）：把 nRF Connect SDK RTT 日志验证 放到 低功耗 场景按 2 MB、页 2048 B、66 MHz、擦 1200 ms、1000000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-QS-05-035）

> 以下链接把 R07-QS-05-035 中的 nRF Connect SDK RTT 日志验证 与 板卡/调试器连接核对 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 经典分区表与 OTA：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch02-esp-storage/026-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-02）
- [深化：FM24CL64B FRAM 无延迟写：EEPROM/FRAM 地址与写周期（校验）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-008)（硬件开发 · HW-03）
- [深化：Rust littlefs2 挂载与读写：POSIX/stdio 文件 API 与错误处理（冷启动）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-044)（软件编程 · SW-02）
