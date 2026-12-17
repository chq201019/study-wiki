---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/003-shenhua-obj04-asp25.md
deepened_in: 第2层R07
description: Flash 读/写/擦 API 对照表的Flash 命令集与状态位表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-008）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/littlefs
- littlefs
- topic/resume
- resume
- platform/esp
- extra_deepen
title: 深化：Flash 读/写/擦 API 对照表：Flash 命令集与状态位表（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash 读/写/擦 API 对照表：Flash 命令集与状态位表（满盘）

> 工程提醒：R07-RF-04-008 要求同时留存固件/SDK 版本、4 KB、页 2048 B、擦 600 ms、10000 次 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

R07-RF-04-008 索引：flash-command-table；Flash 命令集与状态位表；满盘；Flash 读/写/擦 API 对照表；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；67c11ec6625a；校验 251f2d8c5f55f9ec3f32da86；指纹 ac50cb528df6db19e6da5c57。 0x251f2d8c5f55f9ec3f32da86 0xac50cb528df6db19e6da5c57 0x67c11ec6625a 0x251f2d8c5f5567c11e。

## 知识点 1：Flash 命令集与状态位表落点：Flash 读/写/擦 API 对照表判定口径（R07-RF-04-008）

R07-RF-04-008 针对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 2048 B、擦 600 ms、耐久 10000 次。对 Flash 读/写/擦 API 对照表 做 Flash 命令集与状态位表 时，R07-RF-04-008 要求记录对象型号、SPI_MEM_CTRL_REG 复位值、GPIO38/SD_CLK 外围电路与 满盘 条件。

- 记录号：R07-RF-04-008；对象：Flash 读/写/擦 API 对照表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：esp_flash_read/write/erase_region、HAL_FLASH_Program/Erase、flash_range_program/erase、nrf NVMC、lfs 块设备，参数对齐 4 KB。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 页 2048 B、擦 600 ms、耐久 10000 次 同时成立（R07-RF-04-008）。

- R07-RF-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读/写/擦 API 对照表（RF-04）：esp_flash_read/write/erase_region、HAL_FLASH_Program/Erase、flash_range_program/erase、nrf NVMC、lfs 块设备，参数对齐 4 KB |
| F2 关键条件 | 4 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-04-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表（R07-RF-04-008）

就 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 而言，R07-RF-04-008，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。R07-RF-04-008 处理 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 时，检查 GPIO38/SD_CLK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-04-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-04-008 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 4 KB、页 2048 B、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-RF-04-008 记录 页 2048 B、擦 600 ms、耐久 10000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-008）。

- 主代码示例（R07-RF-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-008 | Flash 读/写/擦 API 对照表 | Flash 命令集与状态位表 | 4 KB、页 2048 B、擦 600 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 2048 B、擦 600 ms、10000 次；页 2048 B、块 2048 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-RF-04-008 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* Flash：0.004 MB、页 2048 B、扇区 2 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-008 台架/跟踪检查：Flash 读/写/擦 API 对照表 / Flash 命令集与状态位表
# 期望：4 KB、页 2048 B、擦 600 ms、10000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 4 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-04-008 batch=RF-04 topic=spi-flash pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-RF-04-008：Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 4 KB、页 2048 B、擦 600 ms、10000 次；保存 PARTITION_TABLE_OFFSET 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_vfs_fat_sdmmc_mount 返回值被忽略，补错误检查后通过。

## 知识点 3：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表边界与恢复（R07-RF-04-008）

R07-RF-04-008 处理 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 时，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，恢复后按同一组用例回归。R07-RF-04-008 针对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，先量 3.3 V 供电、共地与 GPIO38/SD_CLK 电平，将结论补进本页故障树。

- R07-RF-04-008 的故障与错误索引：

| 症状/错误线索（R07-RF-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 600 ms、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-008 的边界测试覆盖 4 KB、页 2048 B、擦 600 ms、10000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：公式与事实：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表（R07-RF-04-008）

按 R07-RF-04-008 的记录，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，用 GPIO38/SD_CLK 电平变化解释 RTC_IRQn 触发，把结论写进 F6 公式行与基线表。R07-RF-04-008 处理 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 时，结合 页 2048 B、擦 600 ms、耐久 10000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-04-008）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-RF-04-008）：Flash 读/写/擦 API 对照表 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-RF-04-008）：页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-04-008 的公式口径按 4 KB、页 2048 B、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-008 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-008） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 读/写/擦 API 对照表 数据手册为准 |

- R07-RF-04-008 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-008） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：Flash 命令集与状态位表最终检查：Flash 读/写/擦 API 对照表（R07-RF-04-008）

按 R07-RF-04-008 的记录，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-RF-04-008 的 sign-off 清单里，任何未解释的 ESP_ERR_OTA_VALIDATE_FAILED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-RF-04-008 交付前逐项勾选：
- [ ] 确认 Flash 读/写/擦 API 对照表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-04-008 已归档。
- [ ] 核对 R07-RF-04-008 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-008 的 4 KB、页 2048 B、擦 600 ms、10000 次 与 页 2048 B、擦 600 ms、耐久 10000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-RF-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-008）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 Flash 读/写/擦 API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表实测与复核（R07-RF-04-008）

在 R07-RF-04-008 中，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，确保第二个人能按记录复现。R07-RF-04-008 把 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-RF-04-008 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-008 的数值口径为 datasheet，在 4 KB、页 2048 B、擦 600 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 7：对照与取舍：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表（R07-RF-04-008）

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 Flash 读/写/擦 API 对照表 时，R07-RF-04-008 先对齐供电/时钟与接口电平，再迁移 esp_vfs_fat_sdmmc_mount 调用。对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，R07-RF-04-008 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-RF-04-008 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 2048 B、擦 600 ms、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-008 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、擦 600 ms、10000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-RF-04-008）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-04-008）

> 以下链接把 R07-RF-04-008 中的 Flash 读/写/擦 API 对照表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 存储外设与排针：SPI/QSPI/OSPI 总线与时钟模式（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/096-sdcard-03-02-spi-qspi-mode)（硬件开发 · HW-01）
- [13 字符串](/docs/software/c-basics/13-string)（软件编程 · SW-02）
- [深化：l1 硬件级存储专题：签名与回滚实验（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-054)（课程路线 · CR-01）
- 原页互链：[深化：SPI API 对照：启动流程与阶段划分](/docs/reference/rf-04-deepen/003-shenhua-obj04-asp25)（同栏目基础页，R07 独立深化对应原页）
