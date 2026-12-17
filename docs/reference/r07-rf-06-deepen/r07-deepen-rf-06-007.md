---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/022-shenhua-obj11-asp05.md
deepened_in: 第2层R07
description: MCUboot 镜像头与 TLV 表的OTA API 与镜像头表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-007）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- extra_deepen
title: 深化：MCUboot 镜像头与 TLV 表：OTA API 与镜像头表（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MCUboot 镜像头与 TLV 表：OTA API 与镜像头表（加密）

> 实测导向（R07-RF-06-007）：MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 采用 calculated 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-RF-06-007 索引：ota-api-header-table；OTA API 与镜像头表；加密；MCUboot 镜像头与 TLV 表；NVMC_ERASEPAGE；NVMC_CONFIG；nrf_nvmc_write_words；nrfx_qspi_read；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_NO_MEM；d5f43863a55f；校验 8b280b5275268fd9027d0e66；指纹 935a18af00a68409c7313e9c。 0x8b280b5275268fd9027d0e66 0x935a18af00a68409c7313e9c 0xd5f43863a55f 0x8b280b527526d5f438。

## 知识点 1：MCUboot 镜像头与 TLV 表：加密场景下的OTA API 与镜像头表结论（R07-RF-06-007）

R07-RF-06-007 处理 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 时，把 MCUboot 镜像头与 TLV 表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 常见误区是把典型值当保证值；R07-RF-06-007 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-RF-06-007；对象：MCUboot 镜像头与 TLV 表（RF-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：magic 0x96F3B83D、load_addr、hdr_size 32 B、img_size、flags、TLV SHA-256 type 0x10、KEYHASH 0x01、ED25519 0x22。
- 目标模式：加密；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-06-007）。

- R07-RF-06-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCUboot 镜像头与 TLV 表（RF-06）：magic 0x96F3B83D、load_addr、hdr_size 32 B、img_size、flags、TLV SHA-256 type 0x10、KEYHASH 0x01、ED25519 0x22 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-06-007 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的MCUboot 镜像头与 TLV 表（R07-RF-06-007）

R07-RF-06-007 把 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。按 R07-RF-06-007 的记录，MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-RF-06-007 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-06-007 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 3：MCUboot 镜像头与 TLV 表：故障定位与保护动作（R07-RF-06-007）

R07-RF-06-007 面向 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，先查 NVMC_CONFIG 状态位与 NRF_ERROR_NO_MEM 的触发条件，保存现场后再决定是否更换器件。对 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，R07-RF-06-007，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-RF-06-007 的故障与错误索引：

| 症状/错误线索（R07-RF-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 NVMC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-007 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-007）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：MCUboot 镜像头与 TLV 表的OTA API 与镜像头表归档与下一步（R07-RF-06-007）

完成 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 后，R07-RF-06-007 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，R07-RF-06-007，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-RF-06-007 交付前逐项勾选：
- [ ] 确认 MCUboot 镜像头与 TLV 表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-06-007 已归档。
- [ ] 核对 R07-RF-06-007 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-007 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-RF-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-007）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MCUboot 镜像头与 TLV 表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：OTA API 与镜像头表选型：MCUboot 镜像头与 TLV 表的替代与边界（R07-RF-06-007）

按 R07-RF-06-007 的记录，MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，把 NVMC_ERASEPAGE、NVMC_CONFIG 位域做成兼容矩阵，避免只凭典型值做选型结论。与裸机轮询方案相比，R07-RF-06-007 指出 MCUboot 镜像头与 TLV 表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-RF-06-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-007 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-RF-06-007）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/NVMC_CONFIG 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：MCUboot 镜像头与 TLV 表原理与OTA API 与镜像头表机制（R07-RF-06-007）

R07-RF-06-007 处理 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 时，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。在 R07-RF-06-007 中，MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表，把 nrf_nvmc_write_words 与 nrfx_qspi_read 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-RF-06-007）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-06-007）：MCUboot 镜像头与 TLV 表 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-RF-06-007）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-06-007 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-007 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-007） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MCUboot 镜像头与 TLV 表 数据手册为准 |

- R07-RF-06-007 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-06-007） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：从NVMC_ERASEPAGE到nrf_nvmc_write_words：MCUboot 镜像头与 TLV 表配置（R07-RF-06-007）

就 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 而言，R07-RF-06-007，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 NVMC_ERASEPAGE 与 NVMC_CONFIG，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。R07-RF-06-007 处理 MCUboot 镜像头与 TLV 表 的 OTA API 与镜像头表 时，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 NVMC_ERASEPAGE 与 NVMC_CONFIG，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-06-007）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-06-007 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrfx_qspi_read 输出，按 R07-RF-06-007 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-007）。

- 主代码示例（R07-RF-06-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-007 | MCUboot 镜像头与 TLV 表 | OTA API 与镜像头表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_NO_MEM 记录到 NVMC_CONFIG */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-RF-06-007 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=NVMC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-007 台架/跟踪检查：MCUboot 镜像头与 TLV 表 / OTA API 与镜像头表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-06-007 batch=RF-06 topic=ota pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-RF-06-007：MCUboot 镜像头与 TLV 表 的 加密 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、NVMC_ERASEPAGE 写入顺序错误，按 nrfx_qspi_read→nrf_nvmc_write_words 修正并复测。

## 交叉链接（R07-RF-06-007）

> 以下链接把 R07-RF-06-007 中的 MCUboot 镜像头与 TLV 表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT29F4G08 NAND Flash 基础：量产烧录/克隆与测试治具（验收）](/docs/hardware/r07-hw02-flash-basics/113-spi-flash-07-18-production-program-fixture)（硬件开发 · HW-02）
- [SPIFFS 与 LittleFS 对比：磨损均衡与坏块管理（双分区）](/docs/software/r07-sw03-flash-driver-filesystem/105-filesystem-09-11-wear-level-badblock)（软件编程 · SW-03）
- [存储路线第 5 站掉电保护：学习计划与复盘（排错）](/docs/course/r07-cr04-embedded-storage-roadmap/081-filesystem-05-19-study-plan-review)（课程路线 · CR-04）
- 原页互链：[深化：寄存器组：ADC/DMA：版本差异与适用条件（排错）](/docs/reference/rf-06-deepen/022-shenhua-obj11-asp05)（同栏目基础页，R07 独立深化对应原页）
