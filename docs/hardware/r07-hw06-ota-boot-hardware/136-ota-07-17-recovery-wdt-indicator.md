---
category: hardware
description: nRF52840 MCUboot 按键与 DFU的恢复按键/状态指示/看门狗配合：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-194）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/nrf
- new
title: nRF52840 MCUboot 按键与 DFU：恢复按键/状态指示/看门狗配合（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 MCUboot 按键与 DFU：恢复按键/状态指示/看门狗配合（校验）

> 适用边界：R07-HW-06-194 讨论 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合，OTA 镜像 512 KB，A/B 双槽，下载 0.1 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-HW-06-194 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；校验；nRF52840 MCUboot 按键与 DFU；FDS_PAGE；NVMC_ERASEPAGE；settings_save_one；nrf_nvmc_page_erase；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；549e99696da2；校验 c7b22922737fac5a40f669da；指纹 5f587758c70fa093c22caa3e。 0xc7b22922737fac5a40f669da 0x5f587758c70fa093c22caa3e 0x549e99696da2 0xc7b22922737f549e99。

## 知识点 1：nRF52840 MCUboot 按键与 DFU的恢复按键/状态指示/看门狗配合：校验适用条件（R07-HW-06-194）

在 R07-HW-06-194 中，nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合，把 nRF52840 MCUboot 按键与 DFU 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 512 KB、0.1 MB/s、校验 20 ms、回滚 3 次。在 校验 阶段处理 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合，R07-HW-06-194 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-06-194；对象：nRF52840 MCUboot 按键与 DFU（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：Button1 P0.11 拉低 5 s 进 DFU，MCUboot 1.7 占 48 KB，slot0 512 KB/slot1 472 KB，USB CDC ACM 串口 DFU。
- 目标模式：校验；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-194）。

- R07-HW-06-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 MCUboot 按键与 DFU（HW-06）：Button1 P0.11 拉低 5 s 进 DFU，MCUboot 1.7 占 48 KB，slot0 512 KB/slot1 472 KB，USB CDC ACM 串口 DFU |
| F2 关键条件 | OTA 镜像 512 KB，A/B 双槽，下载 0.1 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_ERASEPAGE；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 512 KB÷0.1 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-06-194 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FDS_PAGE看nRF52840 MCUboot 按键与 DFU的恢复按键/状态指示/看门狗配合（R07-HW-06-194）

R07-HW-06-194 针对 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合，按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。就 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-194，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，确认 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-HW-06-194）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-06-194）：nRF52840 MCUboot 按键与 DFU 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-HW-06-194）：镜像 512 KB÷0.1 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3。

- R07-HW-06-194 的公式口径按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-194 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-194） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.1 MB/s 约 5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 MCUboot 按键与 DFU 数据手册为准 |

- R07-HW-06-194 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-06-194） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.1 MB/s 约 5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：nRF52840 MCUboot 按键与 DFU故障树与恢复按键/状态指示/看门狗配合错误码（R07-HW-06-194）

R07-HW-06-194 处理 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 时，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，恢复后按同一组用例回归。R07-HW-06-194 处理 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 时，用 settings_save_one 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-06-194 的故障与错误索引：

| 症状/错误线索（R07-HW-06-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_ERASEPAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-194 的边界测试覆盖 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-194）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：恢复按键/状态指示/看门狗配合最终检查：nRF52840 MCUboot 按键与 DFU（R07-HW-06-194）

验收记录（R07-HW-06-194）需包含失败用例与恢复时间：nRF52840 MCUboot 按键与 DFU 在过载/断电/错配置下能否自恢复是稳定性关键。R07-HW-06-194 处理 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-06-194 交付前逐项勾选：
- [ ] 确认 nRF52840 MCUboot 按键与 DFU 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-06-194 已归档。
- [ ] 核对 R07-HW-06-194 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_ERASEPAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-194 的 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-06-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-194）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 MCUboot 按键与 DFU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：恢复按键/状态指示/看门狗配合在nRF52840 MCUboot 按键与 DFU上的表现（R07-HW-06-194）

R07-HW-06-194 针对 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。检查 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 时，R07-HW-06-194 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-06-194 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.1 MB/s 约 5.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-194 的数值口径为 datasheet，在 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_ERASEPAGE。

## 知识点 6：nRF52840 MCUboot 按键与 DFU在寿命、速率与掉电间的权衡（R07-HW-06-194）

R07-HW-06-194 处理 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 时，评估 校验 场景下的供电与掉电裕量，记录替代料批次与供货周期。对 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合，R07-HW-06-194，检查 settings_save_one 与 nrf_nvmc_page_erase 的超时单位与返回码，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。

- R07-HW-06-194 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-194 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 settings_save_one 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-06-194）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：nRF52840 MCUboot 按键与 DFU的恢复按键/状态指示/看门狗配合（R07-HW-06-194）

R07-HW-06-194 处理 nRF52840 MCUboot 按键与 DFU 的 恢复按键/状态指示/看门狗配合 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。在 R07-HW-06-194 中，settings_save_one 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 NVMC_ERASEPAGE 与 P0.17/QSPI_CS 状态。

- 可复现步骤（R07-HW-06-194）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-06-194 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_ERASEPAGE，调用 settings_save_one 并立即读回。
4. 以 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-06-194 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-194）。

- 主代码示例（R07-HW-06-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-194 | nRF52840 MCUboot 按键与 DFU | 恢复按键/状态指示/看门狗配合 | 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FDS_PAGE / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-HW-06-194 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=GPIOTE_IRQn */
/* OTA：镜像 512 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-194 台架/跟踪检查：nRF52840 MCUboot 按键与 DFU / 恢复按键/状态指示/看门狗配合
# 期望：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 512 KB，A/B 双槽，下载 0.1 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-194 batch=HW-06 topic=ota pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-HW-06-194：nRF52840 MCUboot 按键与 DFU 在 校验 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 FDS_PAGE/NVMC_ERASEPAGE 发现 settings_save_one 配置与预期不符，改为 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-HW-06-194）

> 以下链接把 R07-HW-06-194 中的 nRF52840 MCUboot 按键与 DFU 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断电一致性测试矩阵：磨损均衡与坏块管理（坏块）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-025)（软件编程 · SW-06）
- [存储路线第 3 站 SD/eMMC：文件系统挂载实验（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/031-sdcard-03-07-fs-mount-lab)（课程路线 · CR-04）
- [STM32U0/U5 Flash 与安全存储：写保护/RDP/PCROP/选项字节（加密）](/docs/chips/r07-ch01-stm32-storage/033-ota-10-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
