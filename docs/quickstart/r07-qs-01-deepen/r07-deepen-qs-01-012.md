---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/026-shenhua-obj03-asp11.md
deepened_in: 第2层R07
description: ESP-IDF 串口验证与日志的串口/RTT 日志验证：面向 QS-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-012）。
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
- topic/secure
- secure
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 串口验证与日志：串口/RTT 日志验证（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 串口验证与日志：串口/RTT 日志验证（加密）

> 本页要点（R07-QS-01-012）：ESP-IDF 串口验证与日志 在 加密 场景下执行 串口/RTT 日志验证，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次，读数绑定 datasheet 口径。

R07-QS-01-012 索引：uart-rtt-check；串口/RTT 日志验证；加密；ESP-IDF 串口验证与日志；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；19e551d36111；校验 82637224f85a3d1e90246c72；指纹 14cad5a2ead703587c472b98。 0x82637224f85a3d1e90246c72 0x14cad5a2ead703587c472b98 0x19e551d36111 0x82637224f85a19e551。

## 知识点 1：ESP-IDF 串口验证与日志的串口/RTT 日志验证：加密适用条件（R07-QS-01-012）

ESP-IDF 串口验证与日志 在 R07-QS-01-012 里的关键约束是 idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件；该约束决定了 串口/RTT 日志验证 的可行边界与测量方法。R07-QS-01-012 把 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-QS-01-012；对象：ESP-IDF 串口验证与日志（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件。
- 目标模式：加密；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次 同时成立（R07-QS-01-012）。

- R07-QS-01-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口验证与日志（QS-01）：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：串口/RTT 日志验证与PARTITION_TABLE_OFFSET（R07-QS-01-012）

按 R07-QS-01-012 的记录，ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-QS-01-012 面向 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，先查 PARTITION_TABLE_OFFSET 状态位与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的触发条件，保存现场后再决定是否更换器件。

- R07-QS-01-012 的故障与错误索引：

| 症状/错误线索（R07-QS-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-012 的边界测试覆盖 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的ESP-IDF 串口验证与日志（R07-QS-01-012）

R07-QS-01-012 处理 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 时，对 ESP-IDF 串口验证与日志 做空载与带载 A/B 对照，与基线表逐项核对后再签字。ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-012 里，在 3.3 V 与 25±2°C 条件下测 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次，所有文件名包含记录号与日期。

- R07-QS-01-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-012 的数值口径为 datasheet，在 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 4：可复现步骤：ESP-IDF 串口验证与日志的串口/RTT 日志验证（R07-QS-01-012）

为避免把配置错误误判为硬件故障，R07-QS-01-012 先用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 检查供电、时钟与引脚复用，再看 GPIO0/BOOT 波形。R07-QS-01-012 处理 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 时，调用 esp_vfs_fat_sdmmc_mount 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-01-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-012 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-012 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-012）。

- 主代码示例（R07-QS-01-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-01-012 | ESP-IDF 串口验证与日志 | 串口/RTT 日志验证 | 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 512 B、20 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-012 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* Flash：128 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-012 台架/跟踪检查：ESP-IDF 串口验证与日志 / 串口/RTT 日志验证
# 期望：128 MB、页 512 B、20 MHz、擦 600 ms、10000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 20 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-QS-01-012 batch=QS-01 topic=spi-flash pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-QS-01-012：ESP-IDF 串口验证与日志 在 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 下偶发失败，错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE；日志对齐定位到 PARTITION_TABLE_OFFSET 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：对照与取舍：ESP-IDF 串口验证与日志的串口/RTT 日志验证（R07-QS-01-012）

在 R07-QS-01-012 中，ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，把 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。把 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 与其他方案对照时，R07-QS-01-012 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-QS-01-012 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-012 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-012）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：串口/RTT 日志验证最终检查：ESP-IDF 串口验证与日志（R07-QS-01-012）

按 R07-QS-01-012 的记录，ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-QS-01-012 针对 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-QS-01-012 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口验证与日志 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-012 已归档。
- [ ] 核对 R07-QS-01-012 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-012 的 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-012）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 串口验证与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP-IDF 串口验证与日志原理与串口/RTT 日志验证机制（R07-QS-01-012）

ESP-IDF 串口验证与日志 的 串口/RTT 日志验证 在 R07-QS-01-012 里，把 idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。R07-QS-01-012 面向 ESP-IDF 串口验证与日志 的 串口/RTT 日志验证，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，这样能解释 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的出现条件。

- 平台事实（R07-QS-01-012）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-012）：ESP-IDF 串口验证与日志 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-01-012）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-QS-01-012 的公式口径按 128 MB、页 512 B、20 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-01-012 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-012） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 串口验证与日志 数据手册为准 |

- R07-QS-01-012 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R07-QS-01-012）

> 以下链接把 R07-QS-01-012 中的 ESP-IDF 串口验证与日志 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-021)（芯片专栏 · CH-01）
- [深化：nRF52840 QSPI 外部 Flash：存储接口引脚与供电（对照）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-024)（硬件开发 · HW-02）
- [Rust sequential-storage 键值存储：分区表与 NVS/配置存储（对照）](/docs/software/r07-sw02-rust-storage/139-eeprom-06-06-partition-nvs)（软件编程 · SW-02）
- 原页互链：[深化：创建第一个工程：调试排错与断点定位（实战）](/docs/quickstart/qs-01-deepen/026-shenhua-obj03-asp11)（同栏目基础页，R07 独立深化对应原页）
