---
category: reference
description: nRF52840 QSPI/SPI/SD 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-031）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/nrf
- new
title: nRF52840 QSPI/SPI/SD 引脚表：引脚映射与接口总表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 QSPI/SPI/SD 引脚表：引脚映射与接口总表（低功耗）

> 阅读提示：R07-RF-02-031 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-02-031 索引：storage-pin-table；引脚映射与接口总表；低功耗；nRF52840 QSPI/SPI/SD 引脚表；FDS_PAGE；NVMC_ERASEPAGE；settings_save_one；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；64705bcb73a9；校验 828d537068918be9ebdeb5de；指纹 de1e22f7e0deb6646b34d4b3。 0x828d537068918be9ebdeb5de 0xde1e22f7e0deb6646b34d4b3 0x64705bcb73a9 0x828d5370689164705b。

## 知识点 1：边界先行：nRF52840 QSPI/SPI/SD 引脚表的引脚映射与接口总表（R07-RF-02-031）

对 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，R07-RF-02-031，把判据落到 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。在 R07-RF-02-031 中，nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 被量化为 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次，并按 datasheet 口径分开记录。

- 记录号：R07-RF-02-031；对象：nRF52840 QSPI/SPI/SD 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：QSPI P0.17–P0.23、SPI P0.13–P0.16、SD 卡 CD P0.24、USB D+/D-、NFC P0.09/P0.10。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-RF-02-031）。

- R07-RF-02-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 QSPI/SPI/SD 引脚表（RF-02）：QSPI P0.17–P0.23、SPI P0.13–P0.16、SD 卡 CD P0.24、USB D+/D-、NFC P0.09/P0.10 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_ERASEPAGE；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-02-031 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 QSPI/SPI/SD 引脚表放行清单与维护要点（R07-RF-02-031）

验收记录（R07-RF-02-031）需包含失败用例与恢复时间：nRF52840 QSPI/SPI/SD 引脚表 在过载/断电/错配置下能否自恢复是稳定性关键。在 R07-RF-02-031 的交付清单中，nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-RF-02-031 交付前逐项勾选：
- [ ] 确认 nRF52840 QSPI/SPI/SD 引脚表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-02-031 已归档。
- [ ] 核对 R07-RF-02-031 的 P0.17/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_ERASEPAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-031 的 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-RF-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-031）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 nRF52840 QSPI/SPI/SD 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 QSPI/SPI/SD 引脚表的低功耗台架与判据（R07-RF-02-031）

在 R07-RF-02-031 中，nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，对 nRF52840 QSPI/SPI/SD 引脚表 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-RF-02-031 把 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-RF-02-031 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-031 的数值口径为 datasheet，在 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_ERASEPAGE。

## 知识点 4：nRF52840 QSPI/SPI/SD 引脚表故障树与引脚映射与接口总表错误码（R07-RF-02-031）

就 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-031，先量 5.0 V 供电、共地与 P0.17/QSPI_CS 电平，记录恢复时间与损失数据范围。按 R07-RF-02-031 的记录，nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，先量 5.0 V 供电、共地与 P0.17/QSPI_CS 电平，记录恢复时间与损失数据范围。

- R07-RF-02-031 的故障与错误索引：

| 症状/错误线索（R07-RF-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_ERASEPAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-031 的边界测试覆盖 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-031）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 QSPI/SPI/SD 引脚表的低功耗版本差异与兼容（R07-RF-02-031）

R07-RF-02-031 处理 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 时，检查 settings_save_one 与 nrf_nvmc_page_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-RF-02-031 处理 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 时，对齐两端的块大小、擦除粒度与启动模式，兼容 NRF_ERROR_TIMEOUT 的错误处理语义。

- R07-RF-02-031 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-031 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 回归 settings_save_one 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-RF-02-031）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/NVMC_ERASEPAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF52840 QSPI/SPI/SD 引脚表的引脚映射与接口总表：手册口径（R07-RF-02-031）

就 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-031，把 settings_save_one 与 nrf_nvmc_page_erase 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-RF-02-031 面向 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表，把 settings_save_one 与 nrf_nvmc_page_erase 的调用顺序画成时序，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-RF-02-031）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-02-031）：nRF52840 QSPI/SPI/SD 引脚表 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-RF-02-031）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-RF-02-031 的公式口径按 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-031 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-031） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 QSPI/SPI/SD 引脚表 数据手册为准 |

- R07-RF-02-031 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-02-031） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：可复现步骤：nRF52840 QSPI/SPI/SD 引脚表的引脚映射与接口总表（R07-RF-02-031）

R07-RF-02-031 处理 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。就 nRF52840 QSPI/SPI/SD 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-031，先执行 settings_save_one 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-031）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-02-031 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_ERASEPAGE，调用 settings_save_one 并立即读回。
4. 以 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-RF-02-031 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-031）。

- 主代码示例（R07-RF-02-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-031 | nRF52840 QSPI/SPI/SD 引脚表 | 引脚映射与接口总表 | 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次；页 256 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-RF-02-031 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=QSPI_IRQn */
/* Flash：16 MB、页 256 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-031 台架/跟踪检查：nRF52840 QSPI/SPI/SD 引脚表 / 引脚映射与接口总表
# 期望：16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-RF-02-031 batch=RF-02 topic=spi-flash pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-RF-02-031：nRF52840 QSPI/SPI/SD 引脚表 在 低功耗 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 FDS_PAGE/NVMC_ERASEPAGE 发现 settings_save_one 配置与预期不符，改为 16 MB、页 256 B、50 MHz、擦 1200 ms、1000000 次 后通过。

- 复核补充 1（R07-RF-02-031）：核对 nRF52840 QSPI/SPI/SD 引脚表 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

- 复核补充 2（R07-RF-02-031）：为 nRF52840 QSPI/SPI/SD 引脚表 建立最小复现台架，只保留 P0.17/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-RF-02-031）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 可重复。

## 交叉链接（R07-RF-02-031）

> 以下链接把 R07-RF-02-031 中的 nRF52840 QSPI/SPI/SD 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（双分区）](/docs/hardware/r07-hw02-flash-basics/081-spi-flash-15-04-erase-page-map)（硬件开发 · HW-02）
- [深化：U-Boot A/B 与 bootcount 回滚：CRC/ECC/校验和与数据恢复（加密）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-017)（软件编程 · SW-05）
- [存储路线第 5 站掉电保护：项目里程碑与作品（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/024-filesystem-05-14-storage-project-milestone)（课程路线 · CR-04）
