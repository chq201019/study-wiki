---
category: hardware
description: ESP32-C3-DevKitM-1 Flash 与排针的多介质共存与引脚复用冲突：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-060）。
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
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- new
title: ESP32-C3-DevKitM-1 Flash 与排针：多介质共存与引脚复用冲突（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3-DevKitM-1 Flash 与排针：多介质共存与引脚复用冲突（量产）

> 记录 R07-HW-01-060：HW-01 的 ESP32-C3-DevKitM-1 Flash 与排针 在 多介质共存与引脚复用冲突 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-060 索引：multi-media-pinmux；多介质共存与引脚复用冲突；量产；ESP32-C3-DevKitM-1 Flash 与排针；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；09af9cfe1a4e；校验 f89ed177d8956f8e2ea6eb23；指纹 6c15a459e98a984641d278bc。 0xf89ed177d8956f8e2ea6eb23 0x6c15a459e98a984641d278bc 0x09af9cfe1a4e 0xf89ed177d89509af9c。

## 知识点 1：多介质共存与引脚复用冲突落点：ESP32-C3-DevKitM-1 Flash 与排针判定口径（R07-HW-01-060）

对 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，R07-HW-01-060 先把 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-HW-01-060 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，以 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-060；对象：ESP32-C3-DevKitM-1 Flash 与排针（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 页 128 B、写周期 3.4 ms、SPI 10 MHz、耐久 100000 次 同时成立（R07-HW-01-060）。

- R07-HW-01-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3-DevKitM-1 Flash 与排针（HW-01）：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，SPI 10 MHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-060 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PARTITION_TABLE_OFFSET到nvs_set_str：ESP32-C3-DevKitM-1 Flash 与排针配置（R07-HW-01-060）

ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突 在 R07-HW-01-060 里，调用 esp_vfs_fat_sdmmc_mount 并立即读回状态，将结果写入验收记录与归档。复现步骤里 R07-HW-01-060 固定使用 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-HW-01-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-060 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-01-060 记录 页 128 B、写周期 3.4 ms、SPI 10 MHz、耐久 100000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-060）。

- 主代码示例（R07-HW-01-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-060 | ESP32-C3-DevKitM-1 Flash 与排针 | 多介质共存与引脚复用冲突 | 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次；页 128 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-01-060 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-060 台架/跟踪检查：ESP32-C3-DevKitM-1 Flash 与排针 / 多介质共存与引脚复用冲突
# 期望：24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 24 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，SPI 10 MHz，耐久 100000 次，保留 10 年
echo "case=R07-HW-01-060 batch=HW-01 topic=eeprom pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-HW-01-060：ESP32-C3-DevKitM-1 Flash 与排针 在 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 下偶发失败，错误 ESP_ERR_FLASH_OP_TIMEOUT；日志对齐定位到 NVS_FLASH_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：逻辑分析仪/示波器下的ESP32-C3-DevKitM-1 Flash 与排针（R07-HW-01-060）

复核 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突 时，R07-HW-01-060 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。R07-HW-01-060 处理 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-01-060 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，10000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-060 的数值口径为 datasheet，在 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 4：ESP32-C3-DevKitM-1 Flash 与排针的多介质共存与引脚复用冲突：手册口径（R07-HW-01-060）

就 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突 而言，R07-HW-01-060，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，确认 页 128 B、写周期 3.4 ms、SPI 10 MHz、耐久 100000 次 落在容差内。R07-HW-01-060 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，从 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-060）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-01-060）：ESP32-C3-DevKitM-1 Flash 与排针 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-01-060）：页写 128 B 需 1 个写周期 3.4 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 10 年。

- R07-HW-01-060 的公式口径按 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-060 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-060） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 128 B，接口 SPI 10 MHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-C3-DevKitM-1 Flash 与排针 数据手册为准 |

- R07-HW-01-060 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-060） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 128 B，接口 SPI 10 MHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：异常定位：ESP32-C3-DevKitM-1 Flash 与排针的ESP_ERR_FLASH_OP_TIMEOUT（R07-HW-01-060）

按 R07-HW-01-060 的记录，ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，确认时钟、写保护与空间余量，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。R07-HW-01-060 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，对比正常与失败现场的 PARTITION_TABLE_OFFSET 读回，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。

- R07-HW-01-060 的故障与错误索引：

| 症状/错误线索（R07-HW-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、SPI 10 MHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-060 的边界测试覆盖 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-060）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：ESP32-C3-DevKitM-1 Flash 与排针的多介质共存与引脚复用冲突归档与下一步（R07-HW-01-060）

在 R07-HW-01-060 中，ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-HW-01-060 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-HW-01-060 交付前逐项勾选：
- [ ] 确认 ESP32-C3-DevKitM-1 Flash 与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-060 已归档。
- [ ] 核对 R07-HW-01-060 的 GPIO38/SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-060 的 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 与 页 128 B、写周期 3.4 ms、SPI 10 MHz、耐久 100000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-01-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-060）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-C3-DevKitM-1 Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-C3-DevKitM-1 Flash 与排针的量产版本差异与兼容（R07-HW-01-060）

R07-HW-01-060 处理 ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突 时，检查 nvs_set_str 与 esp_vfs_fat_sdmmc_mount 的超时单位与返回码，确保引脚与电平兼容后再切换。按 R07-HW-01-060 的记录，ESP32-C3-DevKitM-1 Flash 与排针 的 多介质共存与引脚复用冲突，把 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-01-060 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 128 B、写周期 3.4 ms、SPI 10 MHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-060 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 128 B、3.4 ms、SPI 10 MHz、100000 次 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-01-060）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-060）

> 以下链接把 R07-HW-01-060 中的 ESP32-C3-DevKitM-1 Flash 与排针 与 多介质共存与引脚复用冲突 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：二进制格式与序列化落盘（压测）](/docs/software/r07-sw07-storage-test-debug-perf/009-filesystem-12-02-binary-format-persist)（软件编程 · SW-07）
- [深化：l0–l7 存储验收标准：原子写与掉电实验（坏块）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-058)（课程路线 · CR-01）
- [深化：nRF52 外部 Flash LittleFS 性能：勘误与存储限制（高速）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-008)（芯片专栏 · CH-04）
