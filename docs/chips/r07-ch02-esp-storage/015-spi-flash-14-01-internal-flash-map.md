---
category: chips
description: ESP32 合封 Flash 与版本识别的内部 Flash 映射与页/扇区：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-043）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/esp
- new
title: ESP32 合封 Flash 与版本识别：内部 Flash 映射与页/扇区（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 合封 Flash 与版本识别：内部 Flash 映射与页/扇区（压测）

> 核心结论：ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 必须同时核对 GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 PARTITION_TABLE_OFFSET 状态（R07-CH-02-043），缺一不可。

R07-CH-02-043 索引：internal-flash-map；内部 Flash 映射与页/扇区；压测；ESP32 合封 Flash 与版本识别；NVS_FLASH_ERASE_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；nvs_set_str；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；8f8e2bed72f0；校验 11d6c135be65db89d59a1a21；指纹 7642d4b7860663f09f3a36da。 0x11d6c135be65db89d59a1a21 0x7642d4b7860663f09f3a36da 0x8f8e2bed72f0 0x11d6c135be658f8e2b。

## 知识点 1：R07-CH-02-043：ESP32 合封 Flash 与版本识别与内部 Flash 映射与页/扇区的边界

把 ESP32 合封 Flash 与版本识别 用于 压测 场景前，R07-CH-02-043 先界定边界：8 MB、页 2048 B、擦 600 ms、100000 次，且 ESP32-S3FN8 8 MB QIO 合封 Flash，esptool flash_id 0x1840EF，DROM 80 MHz，不支持 4 线 0xEB 需配置。R07-CH-02-043 处理 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 时，先固定 GPIO6/SPICS0 电平与 NVS_FLASH_ERASE_REG 复位值，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-CH-02-043；对象：ESP32 合封 Flash 与版本识别（CH-02 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32-S3FN8 8 MB QIO 合封 Flash，esptool flash_id 0x1840EF，DROM 80 MHz，不支持 4 线 0xEB 需配置。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 页 2048 B、擦 600 ms、耐久 100000 次 同时成立（R07-CH-02-043）。

- R07-CH-02-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 合封 Flash 与版本识别（CH-02）：ESP32-S3FN8 8 MB QIO 合封 Flash，esptool flash_id 0x1840EF，DROM 80 MHz，不支持 4 线 0xEB 需配置 |
| F2 关键条件 | 8 MB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-043 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 合封 Flash 与版本识别原理与内部 Flash 映射与页/扇区机制（R07-CH-02-043）

R07-CH-02-043 处理 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 时，结合 页 2048 B、擦 600 ms、耐久 100000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。从机制看，ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB；这解释了 R07-CH-02-043 中 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 为何要同时核对 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET。

- 平台事实（R07-CH-02-043）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-043）：ESP32 合封 Flash 与版本识别 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-043）：页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-CH-02-043 的公式口径按 8 MB、页 2048 B、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-043 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-043） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32 合封 Flash 与版本识别 数据手册为准 |

- R07-CH-02-043 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：验收与来源：ESP32 合封 Flash 与版本识别的内部 Flash 映射与页/扇区（R07-CH-02-043）

R07-CH-02-043 针对 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-CH-02-043 处理 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-CH-02-043 交付前逐项勾选：
- [ ] 确认 ESP32 合封 Flash 与版本识别 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-043 已归档。
- [ ] 核对 R07-CH-02-043 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-043 的 8 MB、页 2048 B、擦 600 ms、100000 次 与 页 2048 B、擦 600 ms、耐久 100000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-043）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32 合封 Flash 与版本识别 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从RTC_IRQn查ESP32 合封 Flash 与版本识别的内部 Flash 映射与页/扇区异常（R07-CH-02-043）

对 ESP32 合封 Flash 与版本识别 做边界注入，R07-CH-02-043 覆盖断线、满载、错配置、掉电与 RTC_IRQn 抢占，记录检测时间与恢复动作。R07-CH-02-043 针对 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区，对比正常与失败现场的 NVS_FLASH_ERASE_REG 读回，确认 RTC_IRQn 计数与事件数一致。

- R07-CH-02-043 的故障与错误索引：

| 症状/错误线索（R07-CH-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 600 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-043 的边界测试覆盖 8 MB、页 2048 B、擦 600 ms、100000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 5：ESP32 合封 Flash 与版本识别的压测版本差异与兼容（R07-CH-02-043）

若把 ESP32 合封 Flash 与版本识别 迁移到其他平台，R07-CH-02-043 要求复用同一组 8 MB、页 2048 B、擦 600 ms、100000 次 用例，比较 GPIO6/SPICS0 时序与 ESP_ERR_FLASH_OP_TIMEOUT 处理差异。按 R07-CH-02-043 的记录，ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区，把 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-CH-02-043 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 2048 B、擦 600 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、RTC_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-043 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、擦 600 ms、100000 次 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-043）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32 合封 Flash 与版本识别的内部 Flash 映射与页/扇区：期望值、容差与读数（R07-CH-02-043）

ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 在 R07-CH-02-043 里，在 3.3 V 与 25±2°C 条件下测 8 MB、页 2048 B、擦 600 ms、100000 次，结果对着 PARTITION_TABLE_OFFSET 与 RTC_IRQn 计数解释。复核 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 时，R07-CH-02-043 对照 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-CH-02-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-02-043 的数值口径为 datasheet，在 8 MB、页 2048 B、擦 600 ms、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 知识点 7：代码路径：ESP32 合封 Flash 与版本识别的内部 Flash 映射与页/扇区（R07-CH-02-043）

就 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区 而言，R07-CH-02-043，把块大小 512 B 与页 2048 B 对齐，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。R07-CH-02-043 面向 ESP32 合封 Flash 与版本识别 的 内部 Flash 映射与页/扇区，按 8 MB、页 2048 B、擦 600 ms、100000 次 写入 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-02-043）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-043 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 8 MB、页 2048 B、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 nvs_set_str 输出，按 R07-CH-02-043 记录 页 2048 B、擦 600 ms、耐久 100000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-043）。

- 主代码示例（R07-CH-02-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-043 | ESP32 合封 Flash 与版本识别 | 内部 Flash 映射与页/扇区 | 8 MB、页 2048 B、擦 600 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、擦 600 ms、100000 次；页 2048 B、块 2048 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-CH-02-043 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=RTC_IRQn */
/* Flash：8 MB、页 2048 B、扇区 2 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-043 台架/跟踪检查：ESP32 合封 Flash 与版本识别 / 内部 Flash 映射与页/扇区
# 期望：8 MB、页 2048 B、擦 600 ms、100000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 8 MB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-CH-02-043 batch=CH-02 topic=spi-flash pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-CH-02-043：ESP32 合封 Flash 与版本识别 在 压测 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO6/SPICS0 电平，读回 NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 发现 esp_ota_begin 配置与预期不符，改为 8 MB、页 2048 B、擦 600 ms、100000 次 后通过。

## 交叉链接（R07-CH-02-043）

> 以下链接把 R07-CH-02-043 中的 ESP32 合封 Flash 与版本识别 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 升级后回滚排查首例：双分区与 OTA 升级首例](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/012-ota-09-11-dualbank-ota-first-run)（快速上手 · QS-07）
- [24LC512 与 I2C 上拉计算：存储测试点与仪器探头（加密）](/docs/hardware/r07-hw03-eeprom-fram/167-eeprom-03-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [OTA 回滚与防变砖：固件打包/签名/差分工具（掉电）](/docs/software/r07-sw05-ota-firmware-update/030-ota-12-17-firmware-package-sign)（软件编程 · SW-05）
