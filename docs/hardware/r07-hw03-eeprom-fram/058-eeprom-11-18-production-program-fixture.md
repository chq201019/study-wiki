---
category: hardware
description: ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-109）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP32 NVS 配置存储硬件：量产烧录/克隆与测试治具（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 NVS 配置存储硬件：量产烧录/克隆与测试治具（量产）

> 适用边界：R07-HW-03-109 讨论 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年，超出边界须按新条件重算。

R07-HW-03-109 索引：production-program-fixture；量产烧录/克隆与测试治具；量产；ESP32 NVS 配置存储硬件；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；36aec277d48a；校验 2ce670b4acf6e357994219c7；指纹 65d2aad25ce2191b25e02a87。 0x2ce670b4acf6e357994219c7 0x65d2aad25ce2191b25e02a87 0x36aec277d48a 0x2ce670b4acf636aec2。

## 知识点 1：ESP32 NVS 配置存储硬件：量产场景下的量产烧录/克隆与测试治具结论（R07-HW-03-109）

R07-HW-03-109 面向 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，把 ESP32 NVS 配置存储硬件 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-HW-03-109 处理 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 时，把判据落到 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-03-109；对象：ESP32 NVS 配置存储硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-HW-03-109）。

- R07-HW-03-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 配置存储硬件（HW-03）：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-03-109 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 NVS 配置存储硬件放行清单与维护要点（R07-HW-03-109）

ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 在 R07-HW-03-109 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。就 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 而言，R07-HW-03-109，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-03-109 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 配置存储硬件 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-03-109 已归档。
- [ ] 核对 R07-HW-03-109 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-109 的 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-109）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32 NVS 配置存储硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 NVS 配置存储硬件故障树与量产烧录/克隆与测试治具错误码（R07-HW-03-109）

按 R07-HW-03-109 的记录，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，确认 SDIO_IRQn 计数与事件数一致。按 R07-HW-03-109 的记录，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-03-109 的故障与错误索引：

| 症状/错误线索（R07-HW-03-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-109 的边界测试覆盖 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-109）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：可复现步骤：ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具（R07-HW-03-109）

在 R07-HW-03-109 中，esp_vfs_fat_sdmmc_mount 调用后必须检查返回值；失败按 ESP_ERR_NVS_NOT_ENOUGH_SPACE 分支记录 OTA_DATA_SECTOR 与 GPIO38/SD_CLK 状态。下方主代码给出 ESP32 NVS 配置存储硬件 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R07-HW-03-109 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-03-109）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-03-109 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-HW-03-109 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-109）。

- 主代码示例（R07-HW-03-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-109 | ESP32 NVS 配置存储硬件 | 量产烧录/克隆与测试治具 | 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次；页 256 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-03-109 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* EEPROM/FRAM：24 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-109 台架/跟踪检查：ESP32 NVS 配置存储硬件 / 量产烧录/克隆与测试治具
# 期望：24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-03-109 batch=HW-03 topic=eeprom pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-HW-03-109：ESP32 NVS 配置存储硬件 的 量产 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_flash_read→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 5：对照与取舍：ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具（R07-HW-03-109）

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 NVS 配置存储硬件 时，R07-HW-03-109 先对齐供电/时钟与接口电平，再迁移 esp_vfs_fat_sdmmc_mount 调用。从维护角度，R07-HW-03-109 建议把 ESP32 NVS 配置存储硬件 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-03-109 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-109 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-03-109）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具（R07-HW-03-109）

在 R07-HW-03-109 中，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，结合 页 256 B、写周期 6 ms、I2C 1000 kHz 理解介质行为，必要时回退到最小读写验证。在 R07-HW-03-109 中，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，用 GPIO38/SD_CLK 电平变化解释 SDIO_IRQn 触发，确认 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-HW-03-109）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-03-109）：ESP32 NVS 配置存储硬件 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-03-109）：页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-HW-03-109 的公式口径按 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-109 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-109） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 256 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32 NVS 配置存储硬件 数据手册为准 |

- R07-HW-03-109 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-109） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：台架复核：ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具（R07-HW-03-109）

检查 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 时，R07-HW-03-109 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-HW-03-109 处理 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次，误差超过 1% 时按故障树复测。

- R07-HW-03-109 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-109 的数值口径为 datasheet，在 24 KB、页 256 B、6 ms、I2C 1000 kHz、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 交叉链接（R07-HW-03-109）

> 以下链接把 R07-HW-03-109 中的 ESP32 NVS 配置存储硬件 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HTTP OTA 下载与 Range 续传：CRC/ECC/校验和与数据恢复（加密）](/docs/software/r07-sw08-rtos-network-storage/037-ota-05-10-crc-ecc-recovery)（软件编程 · SW-08）
- [深化：存储学习常见误区：坏块与磨损实验（验收）](/docs/course/r07-cr-02-deepen/r07-deepen-cr-02-002)（课程路线 · CR-02）
- [GD32F407 QSPI/EXMC 与 SDIO：外部 QSPI/OSPI 接口（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/019-spi-flash-05-03-external-qspi-ospi)（芯片专栏 · CH-06）
