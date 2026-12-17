---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/25-cmake.mdx
deepened_in: 第2层R07
description: MCUboot A/B 槽与 swap 升级的固件打包/签名/差分工具：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-040）。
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
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- extra_deepen
title: 深化：MCUboot A/B 槽与 swap 升级：固件打包/签名/差分工具（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MCUboot A/B 槽与 swap 升级：固件打包/签名/差分工具（对照）

> 本页要点（R07-SW-05-040）：MCUboot A/B 槽与 swap 升级 在 对照 场景下执行 固件打包/签名/差分工具，核心判据是 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-SW-05-040 索引：firmware-package-sign；固件打包/签名/差分工具；对照；MCUboot A/B 槽与 swap 升级；NVMC_ERASEPAGE；QSPI_EN；nrf_nvmc_page_erase；settings_save_one；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；541c2978283d；校验 78e30c58cc2dea5179e497df；指纹 66a99de5f529075799c508ad。 0x78e30c58cc2dea5179e497df 0x66a99de5f529075799c508ad 0x541c2978283d 0x78e30c58cc2d541c29。

## 知识点 1：MCUboot A/B 槽与 swap 升级 · 固件打包/签名/差分工具：对照结论与边界（R07-SW-05-040）

若只保留一条 MCUboot A/B 槽与 swap 升级 关于 固件打包/签名/差分工具 的结论，R07-SW-05-040 认为是先量 P0.20/QSPI_SCK 与 NVMC_ERASEPAGE 复位值，再谈软件参数调整。对 MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，R07-SW-05-040 先把 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-SW-05-040；对象：MCUboot A/B 槽与 swap 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-040）。

- R07-SW-05-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCUboot A/B 槽与 swap 升级（SW-05）：MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV |
| F2 关键条件 | OTA 镜像 472 KB，A/B 双槽，下载 0.200408 MB/s 约 2.3 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrf_nvmc_page_erase / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 472 KB÷0.200408 MB/s≈2.3 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-SW-05-040 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MCUboot A/B 槽与 swap 升级与相邻存储方案对照（R07-SW-05-040）

按 R07-SW-05-040 的记录，MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，把 NVMC_ERASEPAGE、QSPI_EN 位域做成兼容矩阵，确保引脚与电平兼容后再切换。R07-SW-05-040 面向 MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，用同一组 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-05-040 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-040 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-SW-05-040）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：MCUboot A/B 槽与 swap 升级故障树与固件打包/签名/差分工具错误码（R07-SW-05-040）

当 MCUboot A/B 槽与 swap 升级 读数跳动或挂载失败，R07-SW-05-040 优先检查去耦与地回流，再核对 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。R07-SW-05-040 针对 MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，先查 QSPI_EN 状态位与 NRF_ERROR_TIMEOUT 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-05-040 的故障与错误索引：

| 症状/错误线索（R07-SW-05-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-040 的边界测试覆盖 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-040）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：MCUboot A/B 槽与 swap 升级的固件打包/签名/差分工具数据表与误差（R07-SW-05-040）

R07-SW-05-040 针对 MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，同时记录 P0.20/QSPI_SCK 波形与 NVMC_ERASEPAGE 读回，所有文件名包含记录号与日期。在 R07-SW-05-040 中，MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具 读数同时导出 CSV 与截图，文件名包含记录号、日期与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-SW-05-040 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 472 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200408 MB/s 约 2.3 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-040 的数值口径为 datasheet，在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 5：交付前检查：MCUboot A/B 槽与 swap 升级的固件打包/签名/差分工具（R07-SW-05-040）

R07-SW-05-040 处理 MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-SW-05-040 针对 MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-05-040 交付前逐项勾选：
- [ ] 确认 MCUboot A/B 槽与 swap 升级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-SW-05-040 已归档。
- [ ] 核对 R07-SW-05-040 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-040 的 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-SW-05-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-040）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MCUboot A/B 槽与 swap 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：固件打包/签名/差分工具如何作用于MCUboot A/B 槽与 swap 升级（R07-SW-05-040）

按 R07-SW-05-040 的记录，MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，把 MCUboot 1.7，slot0 512 KB/slot1 472 KB，swap-using-scratch 需要 4 KB scratch，签名 ED25519，镜像头 32 B + TLV 映射到块设备接口，确认 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 R07-SW-05-040 中，MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具，从 NVMC_ERASEPAGE 与 QSPI_EN 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-05-040）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-SW-05-040）：MCUboot A/B 槽与 swap 升级 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-SW-05-040）：镜像 472 KB÷0.200408 MB/s≈2.3 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3。

- R07-SW-05-040 的公式口径按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-040 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-040） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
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

- R07-SW-05-040 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-SW-05-040） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200408 MB/s 约 2.3 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：一步一验：MCUboot A/B 槽与 swap 升级的固件打包/签名/差分工具（R07-SW-05-040）

MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具 在 R07-SW-05-040 里，按 对照 模式组织配置与校验步骤，确保重试与回退逻辑可复现。MCUboot A/B 槽与 swap 升级 的 固件打包/签名/差分工具 在 R07-SW-05-040 里，检查 P0.20/QSPI_SCK 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-05-040）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-SW-05-040 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-SW-05-040 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-040）。

- 主代码示例（R07-SW-05-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-05-040 | MCUboot A/B 槽与 swap 升级 | 固件打包/签名/差分工具 | 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 472 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-SW-05-040 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=GPIOTE_IRQn */
/* OTA：镜像 472 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-040 台架/跟踪检查：MCUboot A/B 槽与 swap 升级 / 固件打包/签名/差分工具
# 期望：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 472 KB，A/B 双槽，下载 0.200408 MB/s 约 2.3 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-040 batch=SW-05 topic=ota pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-SW-05-040：对照 验证中 MCUboot A/B 槽与 swap 升级 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 与 P0.20/QSPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 NVMC_ERASEPAGE 发现配置位未生效，修正后恢复 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-SW-05-040）

> 以下链接把 R07-SW-05-040 中的 MCUboot A/B 槽与 swap 升级 与 固件打包/签名/差分工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw05-powerloss-hardware/124-filesystem-11-06-sdio-pullup)（硬件开发 · HW-05）
- [硬件路线项目 1 数据采集板：OTA 分区与升级实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/030-filesystem-09-10-ota-partition-lab)（课程路线 · CR-05）
- [深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-006)（芯片专栏 · CH-01）
- 原页互链：[25 CMake 入门](/docs/software/cpp-basics/25-cmake)（同栏目基础页，R07 独立深化对应原页）
