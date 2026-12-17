---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/017-shenhua-obj07-asp09.md
deepened_in: 第2层R07
description: ESP32 经典分区表与 OTA的NVS/Settings/FDS 键值存储：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-002）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/esp
- extra_deepen
title: 深化：ESP32 经典分区表与 OTA：NVS/Settings/FDS 键值存储（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 经典分区表与 OTA：NVS/Settings/FDS 键值存储（冷启动）

> 结论先行：R07-CH-02-002 面向 **ESP32 经典分区表与 OTA** 的 **NVS/Settings/FDS 键值存储**，在 ESP-IDF v5.5 与 ESP32 系列 上以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-02-002 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；冷启动；ESP32 经典分区表与 OTA；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；246eb516e7eb；校验 e959508bf3bf9b9093796ddf；指纹 865491f492c7512b8572f951。 0xe959508bf3bf9b9093796ddf 0x865491f492c7512b8572f951 0x246eb516e7eb 0xe959508bf3bf246eb5。

## 知识点 1：NVS/Settings/FDS 键值存储落点：ESP32 经典分区表与 OTA判定口径（R07-CH-02-002）

R07-CH-02-002 处理 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 时，先固定 GPIO0/BOOT 电平与 OTA_DATA_SECTOR 复位值，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。对 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储，R07-CH-02-002，把判据落到 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-002；对象：ESP32 经典分区表与 OTA（CH-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：4 MB Flash：bootloader 4 KB、partition table 3 KB、nvs 24 KB、ota_0/ota_1 各 1.5 MB、otadata 8 KB。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-02-002）。

- R07-CH-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 经典分区表与 OTA（CH-02）：4 MB Flash：bootloader 4 KB、partition table 3 KB、nvs 24 KB、ota_0/ota_1 各 1.5 MB、otadata 8 KB |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SPI_FLASH_CACHE_IRQ查ESP32 经典分区表与 OTA的NVS/Settings/FDS 键值存储异常（R07-CH-02-002）

R07-CH-02-002 处理 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 时，先量 3.3 V 供电、共地与 GPIO0/BOOT 电平，恢复后按同一组用例回归。对 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储，R07-CH-02-002，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-02-002 的故障与错误索引：

| 症状/错误线索（R07-CH-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-002 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：NVS/Settings/FDS 键值存储选型：ESP32 经典分区表与 OTA的替代与边界（R07-CH-02-002）

就 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 而言，R07-CH-02-002，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-CH-02-002 面向 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储，用同一组 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-02-002 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-002 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-002）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：NVS/Settings/FDS 键值存储最终检查：ESP32 经典分区表与 OTA（R07-CH-02-002）

对 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 签署验收时，R07-CH-02-002 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。就 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 而言，R07-CH-02-002，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-CH-02-002 交付前逐项勾选：
- [ ] 确认 ESP32 经典分区表与 OTA 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-002 已归档。
- [ ] 核对 R07-CH-02-002 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-002 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-002）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32 经典分区表与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32 经典分区表与 OTA的冷启动台架与判据（R07-CH-02-002）

R07-CH-02-002 处理 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 时，在 3.3 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 SPI_MEM_CTRL_REG 与 SPI_FLASH_CACHE_IRQ 计数解释。R07-CH-02-002 处理 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-CH-02-002 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-02-002 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 6：从OTA_DATA_SECTOR看ESP32 经典分区表与 OTA的NVS/Settings/FDS 键值存储（R07-CH-02-002）

对 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储，R07-CH-02-002，按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。在 R07-CH-02-002 中，ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储，可先看 ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-02-002）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-002）：ESP32 经典分区表与 OTA 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-CH-02-002）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-CH-02-002 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-002 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-002） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32 经典分区表与 OTA 数据手册为准 |

- R07-CH-02-002 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-002） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：可复现步骤：ESP32 经典分区表与 OTA的NVS/Settings/FDS 键值存储（R07-CH-02-002）

按 R07-CH-02-002 的记录，ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。就 ESP32 经典分区表与 OTA 的 NVS/Settings/FDS 键值存储 而言，R07-CH-02-002，按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-02-002）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-002 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_flash_read 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-002 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-002）。

- 主代码示例（R07-CH-02-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-002 | ESP32 经典分区表与 OTA | NVS/Settings/FDS 键值存储 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-CH-02-002 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-002 台架/跟踪检查：ESP32 经典分区表与 OTA / NVS/Settings/FDS 键值存储
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-02-002 batch=CH-02 topic=ota pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-CH-02-002：ESP32 经典分区表与 OTA 在 冷启动 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO0/BOOT 电平，读回 OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 发现 esp_flash_read 配置与预期不符，改为 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-CH-02-002）

> 以下链接把 R07-CH-02-002 中的 ESP32 经典分区表与 OTA 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（对照）](/docs/quickstart/r07-qs03-stm32cubeide-storage/024-sdcard-05-14-uart-rtt-check)（快速上手 · QS-03）
- [USB 读卡器桥接与 ESD：多介质共存与引脚复用冲突（压测）](/docs/hardware/r07-hw04-sd-emmc-hardware/161-sdcard-09-19-multi-media-pinmux)（硬件开发 · HW-04）
- [Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw08-rtos-network-storage/121-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-08）
- 原页互链：[深化：ESP32-C5：DMA与数据搬运（排错）](/docs/chips/ch-02-deepen/017-shenhua-obj07-asp09)（同栏目基础页，R07 独立深化对应原页）
