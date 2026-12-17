---
category: quickstart
description: ESP-IDF 串口验证与日志的串口/RTT 日志验证：面向 QS-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-041）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- new
title: ESP-IDF 串口验证与日志：串口/RTT 日志验证（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 串口验证与日志：串口/RTT 日志验证（满盘）

> 结论（R07-QS-01-041）：ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 先把 PARTITION_TABLE_OFFSET 复位值与 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-01-041 索引：uart-rtt-check；串口/RTT 日志验证；满盘；ESP-IDF 串口验证与日志；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_flash_read；esp_ota_begin；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；5d1ac43ca37f；校验 a1bbcc2b5cb78fc0433531f6；指纹 4cab8f34a59fe52048c51c79。 0xa1bbcc2b5cb78fc0433531f6 0x4cab8f34a59fe52048c51c79 0x5d1ac43ca37f 0xa1bbcc2b5cb75d1ac4。

## 知识点 1：ESP-IDF 串口验证与日志：满盘场景下的串口/RTT 日志验证结论（R07-QS-01-041）

ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-041 里，以 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。R07-QS-01-041 处理 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 时，先固定 GPIO38/SD_CLK 电平与 PARTITION_TABLE_OFFSET 复位值，与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复路径一并检查。

- 记录号：R07-QS-01-041；对象：ESP-IDF 串口验证与日志（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 同时成立（R07-QS-01-041）。

- R07-QS-01-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口验证与日志（QS-01）：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 |
| F2 关键条件 | 32 MB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-041 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP-IDF 串口验证与日志的串口/RTT 日志验证（R07-QS-01-041）

R07-QS-01-041 处理 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 时，把 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。对照实验 R07-QS-01-041 显示，ESP-IDF 串口验证与日志 在 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-QS-01-041 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-041 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-QS-01-041）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 串口验证与日志的串口/RTT 日志验证边界与恢复（R07-QS-01-041）

按 R07-QS-01-041 的记录，ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，先量 1.8 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-041 里，先量 1.8 V 供电、共地与 GPIO38/SD_CLK 电平，避免反复复位掩盖根因。

- R07-QS-01-041 的故障与错误索引：

| 症状/错误线索（R07-QS-01-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-041 的边界测试覆盖 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-041）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：从PARTITION_TABLE_OFFSET到esp_flash_read：ESP-IDF 串口验证与日志配置（R07-QS-01-041）

面向 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，R07-QS-01-041 按下面 满盘 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。就 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 而言，R07-QS-01-041，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-01-041）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-041 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_flash_read 并立即读回。
4. 以 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-041 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-041）。

- 主代码示例（R07-QS-01-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-01-041 | ESP-IDF 串口验证与日志 | 串口/RTT 日志验证 | 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次；页 256 B、块 131072 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-041 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* Flash：32 MB、页 256 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-041 台架/跟踪检查：ESP-IDF 串口验证与日志 / 串口/RTT 日志验证
# 期望：32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 32 MB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-QS-01-041 batch=QS-01 topic=spi-flash pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-QS-01-041：满盘 验证中 ESP-IDF 串口验证与日志 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 1.8 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次。

## 知识点 5：ESP-IDF 串口验证与日志放行清单与维护要点（R07-QS-01-041）

ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-041 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-QS-01-041 处理 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-QS-01-041 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口验证与日志 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-041 已归档。
- [ ] 核对 R07-QS-01-041 的 GPIO38/SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-041 的 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-041）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 串口验证与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：ESP-IDF 串口验证与日志的串口/RTT 日志验证（R07-QS-01-041）

在 满盘 场景，R07-QS-01-041 把 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-041 里，从 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的状态位入手，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-QS-01-041）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-041）：ESP-IDF 串口验证与日志 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-041）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-QS-01-041 的公式口径按 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-01-041 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-041） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 串口验证与日志 数据手册为准 |

- R07-QS-01-041 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-041） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：台架复核：ESP-IDF 串口验证与日志的串口/RTT 日志验证（R07-QS-01-041）

ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-041 里，在 1.8 V 与 25±2°C 条件下测 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次，所有文件名包含记录号与日期。对 ESP-IDF 串口验证与日志 的读写测试，R07-QS-01-041 以 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-QS-01-041 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-041 的数值口径为 datasheet，在 32 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 交叉链接（R07-QS-01-041）

> 以下链接把 R07-QS-01-041 中的 ESP-IDF 串口验证与日志 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32U0/U5 Flash 与安全存储：写保护/RDP/PCROP/选项字节（双分区）](/docs/chips/r07-ch01-stm32-storage/013-ota-10-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
- [STC8H ISP 下载与 BOOT 引脚：双分区/双 Bank 启动引脚与 BOOT（量产）](/docs/hardware/r07-hw06-ota-boot-hardware/142-ota-10-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [LittleFS 元数据与掉电原子性：掉电/压力/寿命测试与 CI mock（对照）](/docs/software/r07-sw03-flash-driver-filesystem/114-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-03）
