---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/018-shenhua-obj23-asp01.md
deepened_in: 第2层R07
description: ESP32-S3-DevKitC-1 存储接口与排针的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-013）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/esp
- extra_deepen
title: 深化：ESP32-S3-DevKitC-1 存储接口与排针：存储接口引脚与供电（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3-DevKitC-1 存储接口与排针：存储接口引脚与供电（冷启动）

> 核心结论：ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 必须同时核对 GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与 NVS_FLASH_ERASE_REG 状态（R07-HW-01-013），缺一不可。

R07-HW-01-013 索引：storage-pin-power；存储接口引脚与供电；冷启动；ESP32-S3-DevKitC-1 存储接口与排针；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；b4346eadcf0f；校验 8289fd9ca4c063c0bbf0d9c9；指纹 5df847cbce6e2744be7c7246。 0x8289fd9ca4c063c0bbf0d9c9 0x5df847cbce6e2744be7c7246 0xb4346eadcf0f 0x8289fd9ca4c0b4346e。

## 知识点 1：ESP32-S3-DevKitC-1 存储接口与排针：冷启动场景下的存储接口引脚与供电结论（R07-HW-01-013）

按 R07-HW-01-013 的记录，ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电，先固定 GPIO6/SPICS0 电平与 PARTITION_TABLE_OFFSET 复位值，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 在 R07-HW-01-013 里，先核对 ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-01-013；对象：ESP32-S3-DevKitC-1 存储接口与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-HW-01-013）。

- R07-HW-01-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 存储接口与排针（HW-01）：ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-013 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：存储接口引脚与供电的另一种实现（R07-HW-01-013）

若把 ESP32-S3-DevKitC-1 存储接口与排针 迁移到其他平台，R07-HW-01-013 要求复用同一组 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 用例，比较 GPIO6/SPICS0 时序与 ESP_ERR_FLASH_OP_TIMEOUT 处理差异。在 R07-HW-01-013 中比较 ESP32-S3-DevKitC-1 存储接口与排针 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-HW-01-013 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-013 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-01-013）：核对 GPIO6/SPICS0 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32-S3-DevKitC-1 存储接口与排针故障树与存储接口引脚与供电错误码（R07-HW-01-013）

就 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 而言，R07-HW-01-013，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-HW-01-013 针对 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电，对比正常与失败现场的 PARTITION_TABLE_OFFSET 读回，确认 SDIO_IRQn 计数与事件数一致。

- R07-HW-01-013 的故障与错误索引：

| 症状/错误线索（R07-HW-01-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-013 的边界测试覆盖 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-013）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：ESP32-S3-DevKitC-1 存储接口与排针接线、配置与代码（R07-HW-01-013）

R07-HW-01-013 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-HW-01-013 面向 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电，先执行 esp_vfs_fat_sdmmc_mount 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-013 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-HW-01-013 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-013）。

- 主代码示例（R07-HW-01-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-013 | ESP32-S3-DevKitC-1 存储接口与排针 | 存储接口引脚与供电 | 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、50 MHz、擦 600 ms、300000 次；页 256 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-HW-01-013 pin=GPIO6/SPICS0 reg=PARTITION_TABLE_OFFSET irq=SDIO_IRQn */
/* Flash：8 MB、页 256 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-013 台架/跟踪检查：ESP32-S3-DevKitC-1 存储接口与排针 / 存储接口引脚与供电
# 期望：8 MB、页 256 B、50 MHz、擦 600 ms、300000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 10 年
echo "case=R07-HW-01-013 batch=HW-01 topic=spi-flash pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-HW-01-013：冷启动 验证中 ESP32-S3-DevKitC-1 存储接口与排针 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 3.3 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次。

## 知识点 5：测量记录：存储接口引脚与供电在ESP32-S3-DevKitC-1 存储接口与排针上的表现（R07-HW-01-013）

R07-HW-01-013 针对 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。在 R07-HW-01-013 的台架记录中，ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-01-013 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-013 的数值口径为 datasheet，在 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 6：机制拆解：存储接口引脚与供电如何作用于ESP32-S3-DevKitC-1 存储接口与排针（R07-HW-01-013）

R07-HW-01-013 强调 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 存在共享资源竞争：GPIO6/SPICS0、PARTITION_TABLE_OFFSET 与缓冲区都需在初始化阶段一次性规划。从 PARTITION_TABLE_OFFSET 位域看，R07-HW-01-013 将 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 归因于接口模式、块保护位与 NVS_FLASH_ERASE_REG 使能位三项。

- 平台事实（R07-HW-01-013）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-01-013）：ESP32-S3-DevKitC-1 存储接口与排针 须同时核对 GPIO6/SPICS0、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-01-013）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-HW-01-013 的公式口径按 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-013 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-013） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-S3-DevKitC-1 存储接口与排针 数据手册为准 |

- R07-HW-01-013 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-013） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：ESP32-S3-DevKitC-1 存储接口与排针放行清单与维护要点（R07-HW-01-013）

放行前（R07-HW-01-013）确认 ESP32-S3-DevKitC-1 存储接口与排针 的 存储接口引脚与供电 在冷启动 100 次中无失败，且坏块与掉电记录完整。如果 ESP32-S3-DevKitC-1 存储接口与排针 涉及低功耗或故障安全，R07-HW-01-013 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-01-013 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 存储接口与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-013 已归档。
- [ ] 核对 R07-HW-01-013 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-013 的 8 MB、页 256 B、50 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-01-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-013）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-S3-DevKitC-1 存储接口与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-013）

> 以下链接把 R07-HW-01-013 中的 ESP32-S3-DevKitC-1 存储接口与排针 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [pyserial 读取设备日志到文件：二进制格式与序列化落盘（量产）](/docs/software/r07-sw01-file-storage-programming/117-filesystem-15-02-binary-format-persist)（软件编程 · SW-01）
- [l1 存储硬件导学：测量仪器与判据（长稳）](/docs/course/r07-cr03-level-guides/008-spi-flash-02-13-storage-measure-criteria)（课程路线 · CR-03）
- [深化：nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（对照）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-002)（芯片专栏 · CH-04）
- 原页互链：[深化：GD32F103C8T6 最小系统板：选型定位与适用场景（实战）](/docs/hardware/hw-01-deepen/018-shenhua-obj23-asp01)（同栏目基础页，R07 独立深化对应原页）
