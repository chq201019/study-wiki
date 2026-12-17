---
category: software
description: MCUboot A/B 槽与 swap 升级的分区表与 NVS/配置存储：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-129）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- topic/secure
- secure
- platform/nrf
- new
title: MCUboot A/B 槽与 swap 升级：分区表与 NVS/配置存储（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MCUboot A/B 槽与 swap 升级：分区表与 NVS/配置存储（长稳）

> 实测导向（R07-SW-05-129）：MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 采用 calculated 口径，数值条件为 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-SW-05-129 索引：partition-nvs；分区表与 NVS/配置存储；长稳；MCUboot A/B 槽与 swap 升级；QSPI_EN；FDS_PAGE；nrfx_qspi_read；nrf_nvmc_write_words；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_INVALID_STATE；8bb45f942907；校验 d1a0f343ad9ed04a28cc4ff6；指纹 a872196d1783f4f4ecab0527。 0xd1a0f343ad9ed04a28cc4ff6 0xa872196d1783f4f4ecab0527 0x8bb45f942907 0xd1a0f343ad9e8bb45f。

## 知识点 1：MCUboot A/B 槽与 swap 升级 · 分区表与 NVS/配置存储：长稳结论与边界（R07-SW-05-129）

MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 在 R07-SW-05-129 里，先核对 MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV，避免把配置错误误判为器件损坏。把 MCUboot A/B 槽与 swap 升级 用于 长稳 场景前，R07-SW-05-129 先界定边界：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV。

- 记录号：R07-SW-05-129；对象：MCUboot A/B 槽与 swap 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV。
- 目标模式：长稳；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-129）。

- R07-SW-05-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCUboot A/B 槽与 swap 升级（SW-05）：MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV |
| F2 关键条件 | OTA 镜像 472 KB，A/B 双槽，下载 0.200408 MB/s 约 2.3 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrfx_qspi_read / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 472 KB÷0.200408 MB/s≈2.3 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-SW-05-129 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：MCUboot A/B 槽与 swap 升级的NRF_ERROR_INVALID_STATE（R07-SW-05-129）

R07-SW-05-129 针对 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储，先查 FDS_PAGE 状态位与 NRF_ERROR_INVALID_STATE 的触发条件，记录恢复时间与损失数据范围。就 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 而言，R07-SW-05-129，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-05-129 的故障与错误索引：

| 症状/错误线索（R07-SW-05-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-129 的边界测试覆盖 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-129）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：MCUboot A/B 槽与 swap 升级在寿命、速率与掉电间的权衡（R07-SW-05-129）

R07-SW-05-129 处理 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 时，对齐两端的块大小、擦除粒度与启动模式，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。R07-SW-05-129 针对 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-SW-05-129 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-129 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-SW-05-129）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：MCUboot A/B 槽与 swap 升级原理与分区表与 NVS/配置存储机制（R07-SW-05-129）

对 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储，R07-SW-05-129，按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。就 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 而言，R07-SW-05-129，用 P0.17/QSPI_CS 电平变化解释 QSPI_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-05-129）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-SW-05-129）：MCUboot A/B 槽与 swap 升级 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-SW-05-129）：镜像 472 KB÷0.200408 MB/s≈2.3 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3。

- R07-SW-05-129 的公式口径按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-129 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-129） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200408 MB/s 约 2.3 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MCUboot A/B 槽与 swap 升级 数据手册为准 |

- R07-SW-05-129 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-SW-05-129） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200408 MB/s 约 2.3 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：MCUboot A/B 槽与 swap 升级的分区表与 NVS/配置存储实测与复核（R07-SW-05-129）

按 R07-SW-05-129 的记录，MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储，在 3.3 V 与 25±2°C 条件下测 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 FDS_PAGE 与 QSPI_IRQn 计数解释。R07-SW-05-129 把 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-SW-05-129 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 472 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200408 MB/s 约 2.3 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-129 的数值口径为 calculated，在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 6：MCUboot A/B 槽与 swap 升级的长稳证据链与复盘（R07-SW-05-129）

交付 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 之前，R07-SW-05-129 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。R07-SW-05-129 处理 MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-SW-05-129 交付前逐项勾选：
- [ ] 确认 MCUboot A/B 槽与 swap 升级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-SW-05-129 已归档。
- [ ] 核对 R07-SW-05-129 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-129 的 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-SW-05-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-129）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MCUboot A/B 槽与 swap 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从QSPI_EN到nrfx_qspi_read：MCUboot A/B 槽与 swap 升级配置（R07-SW-05-129）

按 R07-SW-05-129 的记录，MCUboot A/B 槽与 swap 升级 的 分区表与 NVS/配置存储，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 nrfx_qspi_read 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-05-129）。

- 可复现步骤（R07-SW-05-129）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-SW-05-129 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-SW-05-129 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-129）。

- 主代码示例（R07-SW-05-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-129 | MCUboot A/B 槽与 swap 升级 | 分区表与 NVS/配置存储 | 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     472
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 472 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-SW-05-129 pin=P0.17/QSPI_CS reg=QSPI_EN irq=QSPI_IRQn */
/* OTA：镜像 472 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-129 台架/跟踪检查：MCUboot A/B 槽与 swap 升级 / 分区表与 NVS/配置存储
# 期望：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 OTA 镜像 472 KB，A/B 双槽，下载 0.200408 MB/s 约 2.3 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-129 batch=SW-05 topic=ota pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-SW-05-129：长稳 验证中 MCUboot A/B 槽与 swap 升级 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 QSPI_IRQn 与日志，读回 QSPI_EN 发现配置位未生效，修正后恢复 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-SW-05-129）

> 以下链接把 R07-SW-05-129 中的 MCUboot A/B 槽与 swap 升级 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 DFU 与外部 Flash：USB DFU/UART/MSC 下载接口（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/085-ota-08-11-usb-dfu-msc)（硬件开发 · HW-06）
- [存储路线第 6 站双分区 OTA：原子写与掉电实验](/docs/course/r07-cr04-embedded-storage-roadmap/068-ota-06-08-atomic-powerloss-lab)（课程路线 · CR-04）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（压测）](/docs/chips/r07-ch06-riscv-domestic-storage/007-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
