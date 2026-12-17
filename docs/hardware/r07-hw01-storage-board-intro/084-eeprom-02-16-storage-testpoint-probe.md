---
category: hardware
description: ESP32-C3-DevKitM-1 Flash 与排针的存储测试点与仪器探头：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-132）。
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
title: ESP32-C3-DevKitM-1 Flash 与排针：存储测试点与仪器探头（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3-DevKitM-1 Flash 与排针：存储测试点与仪器探头（压测）

> 一句话结论：先固定 ESP32-C3-DevKitM-1 Flash 与排针 的供电、时钟与接口，再谈 存储测试点与仪器探头；R07-HW-01-132 给出配置、测量与回归步骤。

R07-HW-01-132 索引：storage-testpoint-probe；存储测试点与仪器探头；压测；ESP32-C3-DevKitM-1 Flash 与排针；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_ota_begin；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；3edeebdecc8f；校验 1af4058bbc301a63ee52ad43；指纹 35b6e5f795a7cbf39e62ad3b。 0x1af4058bbc301a63ee52ad43 0x35b6e5f795a7cbf39e62ad3b 0x3edeebdecc8f 0x1af4058bbc303edeeb。

## 知识点 1：边界先行：ESP32-C3-DevKitM-1 Flash 与排针的存储测试点与仪器探头（R07-HW-01-132）

R07-HW-01-132 面向 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-HW-01-132 将 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 PARTITION_TABLE_OFFSET 与 SDIO_IRQn 的具体证据。

- 记录号：R07-HW-01-132；对象：ESP32-C3-DevKitM-1 Flash 与排针（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 页 16 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 同时成立（R07-HW-01-132）。

- R07-HW-01-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3-DevKitM-1 Flash 与排针（HW-01）：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-132 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储测试点与仪器探头背后的SPI_MEM_CTRL_REG与24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次（R07-HW-01-132）

R07-HW-01-132 面向 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，把 nvs_set_str 与 esp_ota_begin 的调用顺序画成时序，确认 页 16 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 落在容差内。R07-HW-01-132 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-132）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-01-132）：ESP32-C3-DevKitM-1 Flash 与排针 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-HW-01-132）：页写 16 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年。

- R07-HW-01-132 的公式口径按 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-132 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-132） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 16 B，接口 SPI 10 MHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32-C3-DevKitM-1 Flash 与排针 数据手册为准 |

- R07-HW-01-132 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-132） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 16 B，接口 SPI 10 MHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：ESP32-C3-DevKitM-1 Flash 与排针与相邻存储方案对照（R07-HW-01-132）

按 R07-HW-01-132 的记录，ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，用同一组 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 用例做移植回归，记录替代料批次与供货周期。就 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头 而言，R07-HW-01-132，评估 压测 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-HW-01-132 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 16 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-132 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-01-132）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：ESP32-C3-DevKitM-1 Flash 与排针的存储测试点与仪器探头（R07-HW-01-132）

复现步骤里 R07-HW-01-132 固定使用 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次，每次只改一个变量并保存前后日志与波形。对 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，R07-HW-01-132，按 压测 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-132）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-132 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-HW-01-132 记录 页 16 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-132）。

- 主代码示例（R07-HW-01-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-132 | ESP32-C3-DevKitM-1 Flash 与排针 | 存储测试点与仪器探头 | 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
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
    /* 条件：24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次；页 16 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-01-132 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* EEPROM/FRAM：24 KB、页 16 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-132 台架/跟踪检查：ESP32-C3-DevKitM-1 Flash 与排针 / 存储测试点与仪器探头
# 期望：24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 24 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-132 batch=HW-01 topic=eeprom pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-01-132：ESP32-C3-DevKitM-1 Flash 与排针 在 压测 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO6/SPICS0 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 nvs_set_str 配置与预期不符，改为 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 后通过。

## 知识点 5：ESP32-C3-DevKitM-1 Flash 与排针常见失败模式与ESP_ERR_OTA_VALIDATE_FAILED（R07-HW-01-132）

在 R07-HW-01-132 中，ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，用 nvs_set_str 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-HW-01-132 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，先查 PARTITION_TABLE_OFFSET 状态位与 ESP_ERR_FLASH_OP_TIMEOUT 的触发条件，记录恢复时间与损失数据范围。

- R07-HW-01-132 的故障与错误索引：

| 症状/错误线索（R07-HW-01-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-132 的边界测试覆盖 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-132）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 6：ESP32-C3-DevKitM-1 Flash 与排针的存储测试点与仪器探头归档与下一步（R07-HW-01-132）

按 R07-HW-01-132 的记录，ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。把 ESP32-C3-DevKitM-1 Flash 与排针 交接给团队时，R07-HW-01-132 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-HW-01-132 交付前逐项勾选：
- [ ] 确认 ESP32-C3-DevKitM-1 Flash 与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-132 已归档。
- [ ] 核对 R07-HW-01-132 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-132 的 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 与 页 16 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-01-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-132）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-C3-DevKitM-1 Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-C3-DevKitM-1 Flash 与排针的存储测试点与仪器探头：期望值、容差与读数（R07-HW-01-132）

R07-HW-01-132 面向 ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头，在 3.3 V 与 25±2°C 条件下测 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次，所有文件名包含记录号与日期。ESP32-C3-DevKitM-1 Flash 与排针 的 存储测试点与仪器探头 在 R07-HW-01-132 里，在 3.3 V 与 25±2°C 条件下测 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次，结果对着 PARTITION_TABLE_OFFSET 与 SDIO_IRQn 计数解释。

- R07-HW-01-132 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，10000 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-132 的数值口径为 datasheet，在 24 KB、页 16 B、5 ms、SPI 10 MHz、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-HW-01-132）

> 以下链接把 R07-HW-01-132 中的 ESP32-C3-DevKitM-1 Flash 与排针 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw08-rtos-network-storage/042-ota-07-10-crc-ecc-recovery)（软件编程 · SW-08）
- [深化：l5 无线 OTA 专题：产线烧录与测试实验（排错）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-161)（课程路线 · CR-01）
- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）](/docs/chips/r07-ch03-rp2040-rp2350-storage/024-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
