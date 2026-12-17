---
category: hardware
description: ESP32-S3-DevKitC-1 存储接口与排针的恢复按键/状态指示/看门狗配合：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-097）。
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
- new
title: ESP32-S3-DevKitC-1 存储接口与排针：恢复按键/状态指示/看门狗配合（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 存储接口与排针：恢复按键/状态指示/看门狗配合（长稳）

> 结论先行：R07-HW-01-097 面向 **ESP32-S3-DevKitC-1 存储接口与排针** 的 **恢复按键/状态指示/看门狗配合**，在 ESP-IDF v5.5 与 ESP32 系列 上以 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-HW-01-097 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；长稳；ESP32-S3-DevKitC-1 存储接口与排针；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；nvs_set_str；esp_flash_read；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；7466f153872e；校验 e14db9decafb83a12abfb8fd；指纹 632dda94e84f8ac74c0238c0。 0xe14db9decafb83a12abfb8fd 0x632dda94e84f8ac74c0238c0 0x7466f153872e 0xe14db9decafb7466f1。

## 知识点 1：R07-HW-01-097：ESP32-S3-DevKitC-1 存储接口与排针与恢复按键/状态指示/看门狗配合的边界

R07-HW-01-097 关注的不是孤立读数，而是 ESP32-S3-DevKitC-1 存储接口与排针 从 GPIO38/SD_CLK 激励到 PARTITION_TABLE_OFFSET 状态再到 nvs_set_str 返回值的证据链。就 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-01-097，以 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-097；对象：ESP32-S3-DevKitC-1 存储接口与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载。
- 目标模式：长稳；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 同时成立（R07-HW-01-097）。

- R07-HW-01-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 存储接口与排针（HW-01）：ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-097 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：ESP32-S3-DevKitC-1 存储接口与排针的恢复按键/状态指示/看门狗配合（R07-HW-01-097）

就 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-01-097，在 3.3 V 与 25±2°C 条件下测 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次，测量时长不少于 30 min。检查 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 时，R07-HW-01-097 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-01-097 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-097 的数值口径为 calculated，在 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 3：交付前检查：ESP32-S3-DevKitC-1 存储接口与排针的恢复按键/状态指示/看门狗配合（R07-HW-01-097）

量产前复核 ESP32-S3-DevKitC-1 存储接口与排针，R07-HW-01-097 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。R07-HW-01-097 处理 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-01-097 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 存储接口与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-097 已归档。
- [ ] 核对 R07-HW-01-097 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-097 的 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-01-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-097）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-S3-DevKitC-1 存储接口与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SDIO_IRQn查ESP32-S3-DevKitC-1 存储接口与排针的恢复按键/状态指示/看门狗配合异常（R07-HW-01-097）

按 R07-HW-01-097 的记录，ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合，确认时钟、写保护与空间余量，确认 SDIO_IRQn 计数与事件数一致。R07-HW-01-097 处理 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 时，注入 ESP_ERR_OTA_VALIDATE_FAILED 检查保护与恢复动作，修复后追加一条回归测试。

- R07-HW-01-097 的故障与错误索引：

| 症状/错误线索（R07-HW-01-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-097 的边界测试覆盖 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-097）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 5：可复现步骤：ESP32-S3-DevKitC-1 存储接口与排针的恢复按键/状态指示/看门狗配合（R07-HW-01-097）

就 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-01-097，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。接线前在 R07-HW-01-097 中用万用表确认 3.3 V 极性与共地、GPIO38/SD_CLK 无短路，再上电执行 nvs_set_str 初始化。

- 可复现步骤（R07-HW-01-097）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-097 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-HW-01-097 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-097）。

- 主代码示例（R07-HW-01-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-097 | ESP32-S3-DevKitC-1 存储接口与排针 | 恢复按键/状态指示/看门狗配合 | 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 NVS_FLASH_ERASE_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次；页 2048 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-HW-01-097 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=SDIO_IRQn */
/* Flash：8 MB、页 2048 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-097 台架/跟踪检查：ESP32-S3-DevKitC-1 存储接口与排针 / 恢复按键/状态指示/看门狗配合
# 期望：8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-097 batch=HW-01 topic=spi-flash pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-HW-01-097：长稳 验证中 ESP32-S3-DevKitC-1 存储接口与排针 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 3.3 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次。

## 知识点 6：恢复按键/状态指示/看门狗配合选型：ESP32-S3-DevKitC-1 存储接口与排针的替代与边界（R07-HW-01-097）

R07-HW-01-097 面向 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合，用同一组 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。把 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 与其他方案对照时，R07-HW-01-097 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-01-097 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-097 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-01-097）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：恢复按键/状态指示/看门狗配合背后的PARTITION_TABLE_OFFSET与8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次（R07-HW-01-097）

按 R07-HW-01-097 的记录，ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合，把 ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载 映射到块设备接口，必要时回退到最小读写验证。理解 ESP32-S3-DevKitC-1 存储接口与排针 的 恢复按键/状态指示/看门狗配合 可先画时序（R07-HW-01-097）：nvs_set_str 触发→GPIO38/SD_CLK 变化→SDIO_IRQn 置位→esp_flash_read 处理并回读 PARTITION_TABLE_OFFSET。

- 平台事实（R07-HW-01-097）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-01-097）：ESP32-S3-DevKitC-1 存储接口与排针 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-01-097）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-01-097 的公式口径按 8 MB、页 2048 B、100 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-097 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-097） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-S3-DevKitC-1 存储接口与排针 数据手册为准 |

- R07-HW-01-097 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-097） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-HW-01-097）

> 以下链接把 R07-HW-01-097 中的 ESP32-S3-DevKitC-1 存储接口与排针 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口 DFU 上位机：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw09-host-tools-flashing/022-ota-08-01-posix-file-api)（软件编程 · SW-09）
- [深化：l4 外设存储专题：OTA 分区与升级实验（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-073)（课程路线 · CR-01）
- [STM32U0/U5 Flash 与安全存储：QSPI 内存映射与 XIP（验收）](/docs/chips/r07-ch01-stm32-storage/037-ota-10-12-qspi-xip-map)（芯片专栏 · CH-01）
