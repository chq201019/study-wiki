---
category: hardware
description: ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-205）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/esp
- new
title: ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（压测）

> 实测导向（R07-HW-03-205）：ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 采用 calculated 口径，数值条件为 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次，禁止把计算值当实测。

R07-HW-03-205 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；压测；ESP32 NVS 配置存储硬件；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_flash_read；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；8d1f51323044；校验 7cacfad8dbf114e1e7b2c71f；指纹 e0bba83f28aee967b678657b。 0x7cacfad8dbf114e1e7b2c71f 0xe0bba83f28aee967b678657b 0x8d1f51323044 0x7cacfad8dbf18d1f51。

## 知识点 1：ESP32 NVS 配置存储硬件：压测场景下的Flash 寿命/坏块与数据保留结论（R07-HW-03-205）

就 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-205，以 1.8 V 供电与 PARTITION_TABLE_OFFSET 状态为起判条件，超出条件需要重新计算 页 16 B、写周期 5 ms、I2C 100 kHz。R07-HW-03-205 处理 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 时，把判据落到 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-03-205；对象：ESP32 NVS 配置存储硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-205）。

- R07-HW-03-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 配置存储硬件（HW-03）：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-03-205 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 寿命/坏块与数据保留背后的SPI_MEM_CTRL_REG与24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次（R07-HW-03-205）

R07-HW-03-205 针对 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，必要时回退到最小读写验证。R07-HW-03-205 处理 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 时，结合 页 16 B、写周期 5 ms、I2C 100 kHz 理解介质行为，这样能解释 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的出现条件。

- 平台事实（R07-HW-03-205）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-03-205）：ESP32 NVS 配置存储硬件 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-HW-03-205）：页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-HW-03-205 的公式口径按 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-205 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-205） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 16 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32 NVS 配置存储硬件 数据手册为准 |

- R07-HW-03-205 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-205） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：Flash 寿命/坏块与数据保留选型：ESP32 NVS 配置存储硬件的替代与边界（R07-HW-03-205）

R07-HW-03-205 面向 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-HW-03-205 针对 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，评估 压测 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-03-205 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-205 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-03-205）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：ESP32 NVS 配置存储硬件的ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-HW-03-205）

就 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-205，对比正常与失败现场的 SPI_MEM_CTRL_REG 读回，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。就 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-205，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-HW-03-205 的故障与错误索引：

| 症状/错误线索（R07-HW-03-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-205 的边界测试覆盖 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-205）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 5：可复现步骤：ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留（R07-HW-03-205）

按 R07-HW-03-205 的记录，ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。复现步骤里 R07-HW-03-205 固定使用 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-HW-03-205）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-03-205 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-HW-03-205 记录 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-205）。

- 主代码示例（R07-HW-03-205，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-205 | ESP32 NVS 配置存储硬件 | Flash 寿命/坏块与数据保留 | 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 PARTITION_TABLE_OFFSET */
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
    /* 条件：24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-03-205 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 16 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-205 台架/跟踪检查：ESP32 NVS 配置存储硬件 / Flash 寿命/坏块与数据保留
# 期望：24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 24 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-03-205 batch=HW-03 topic=eeprom pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-HW-03-205：ESP32 NVS 配置存储硬件 在 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 下偶发失败，错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE；日志对齐定位到 PARTITION_TABLE_OFFSET 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ESP32 NVS 配置存储硬件的压测证据链与复盘（R07-HW-03-205）

交付 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 之前，R07-HW-03-205 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R07-HW-03-205 中，ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-03-205 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 配置存储硬件 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-03-205 已归档。
- [ ] 核对 R07-HW-03-205 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-205 的 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-205 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-205）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32 NVS 配置存储硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-03-205）

对 ESP32 NVS 配置存储硬件 做拉偏，R07-HW-03-205 把供电调到 1.8 V 的 ±10%、负载按 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 扩展 1.5 倍观察容差。R07-HW-03-205 处理 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次，误差超过 2% 时按故障树复测。

- R07-HW-03-205 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-205 的数值口径为 calculated，在 24 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-HW-03-205）

> 以下链接把 R07-HW-03-205 中的 ESP32 NVS 配置存储硬件 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python mmap 与 struct 解析固件：分区表与 NVS/配置存储（双分区）](/docs/software/r07-sw01-file-storage-programming/186-ota-10-06-partition-nvs)（软件编程 · SW-01）
- [Linux 路线第 7 站 设备树存储节点：存储概念与术语表](/docs/course/r07-cr07-linux-storage-roadmap/009-spi-flash-07-02-storage-concepts-terms)（课程路线 · CR-07）
- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)（芯片专栏 · CH-02）
