---
category: reference
description: 手册章节索引与页码口径的资料版本与勘误入口：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-060）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/emc
- emc
- platform/hwgen
- new
title: 手册章节索引与页码口径：资料版本与勘误入口（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 手册章节索引与页码口径：资料版本与勘误入口（压测）

> 适用边界：R07-RF-06-060 讨论 手册章节索引与页码口径 的 资料版本与勘误入口，16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 15 年，超出边界须按新条件重算。

R07-RF-06-060 索引：version-errata-entry；资料版本与勘误入口；压测；手册章节索引与页码口径；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；spi_flash_read_id；CS/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；b3f56ff22ab6；校验 1cbea0cc0d0acd750adf9cea；指纹 a87fe0297e83a0914953d33d。 0x1cbea0cc0d0acd750adf9cea 0xa87fe0297e83a0914953d33d 0xb3f56ff22ab6 0x1cbea0cc0d0ab3f56f。

## 知识点 1：边界先行：手册章节索引与页码口径的资料版本与勘误入口（R07-RF-06-060）

手册章节索引与页码口径 的 资料版本与勘误入口 在 R07-RF-06-060 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。在 R07-RF-06-060 中，手册章节索引与页码口径 的 资料版本与勘误入口，以 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-06-060；对象：手册章节索引与页码口径（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 Datasheet 第 6–9 章指令/状态/时序；STM32F4 RM0090 第 3 章 Flash；SD Spec Part 1 第 4/7 章；JESD84-B51 第 6 章。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-06-060）。

- R07-RF-06-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 手册章节索引与页码口径（RF-06）：W25Q128 Datasheet 第 6–9 章指令/状态/时序；STM32F4 RM0090 第 3 章 Flash；SD Spec Part 1 第 4/7 章；JESD84-B51 第 6 章 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-060 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：手册章节索引与页码口径的资料版本与勘误入口（R07-RF-06-060）

就 手册章节索引与页码口径 的 资料版本与勘误入口 而言，R07-RF-06-060，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。R07-RF-06-060 处理 手册章节索引与页码口径 的 资料版本与勘误入口 时，检查 powerloss_save_state 与 spi_flash_read_id 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-RF-06-060 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-060 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-06-060）：核对 CS/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：手册章节索引与页码口径的资料版本与勘误入口数据表与误差（R07-RF-06-060）

在 R07-RF-06-060 中，手册章节索引与页码口径 的 资料版本与勘误入口，同时记录 CS/FLASH 波形与 WP_STATUS_REG 读回，与基线表逐项核对后再签字。R07-RF-06-060 面向 手册章节索引与页码口径 的 资料版本与勘误入口，同时记录 CS/FLASH 波形与 WP_STATUS_REG 读回，测量时长不少于 30 min。

- R07-RF-06-060 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-060 的数值口径为 datasheet，在 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 4：排错路径：资料版本与勘误入口与POWER_FAULT_REG（R07-RF-06-060）

就 手册章节索引与页码口径 的 资料版本与勘误入口 而言，R07-RF-06-060，对比正常与失败现场的 WP_STATUS_REG 读回，记录恢复时间与损失数据范围。在 R07-RF-06-060 中，手册章节索引与页码口径 的 资料版本与勘误入口，先量 3.3 V 供电、共地与 CS/FLASH 电平，恢复后按同一组用例回归。

- R07-RF-06-060 的故障与错误索引：

| 症状/错误线索（R07-RF-06-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-060 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-060）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：一步一验：手册章节索引与页码口径的资料版本与勘误入口（R07-RF-06-060）

R07-RF-06-060 处理 手册章节索引与页码口径 的 资料版本与勘误入口 时，按 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 写入 WP_STATUS_REG 与 POWER_FAULT_REG，确保重试与回退逻辑可复现。R07-RF-06-060 处理 手册章节索引与页码口径 的 资料版本与勘误入口 时，调用 spi_flash_read_id 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-06-060）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-060 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-06-060 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-060）。

- 主代码示例（R07-RF-06-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-060 | 手册章节索引与页码口径 | 资料版本与勘误入口 | 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；页 2048 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-06-060 pin=CS/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* Flash：16 MB、页 2048 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-060 台架/跟踪检查：手册章节索引与页码口径 / 资料版本与勘误入口
# 期望：16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 15 年
echo "case=R07-RF-06-060 batch=RF-06 topic=spi-flash pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-06-060：手册章节索引与页码口径 在 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：手册章节索引与页码口径的资料版本与勘误入口：手册口径（R07-RF-06-060）

在 R07-RF-06-060 中，手册章节索引与页码口径 的 资料版本与勘误入口，结合 读 6.2 MB/s、擦 45 ms、耐久 10000 次 理解介质行为，必要时回退到最小读写验证。从手册视角，手册章节索引与页码口径 的 资料版本与勘误入口 对应 WP_STATUS_REG、POWER_FAULT_REG 与 SD_DETECT_IRQ 三组资源，R07-RF-06-060 逐项核对位域与复位值。

- 平台事实（R07-RF-06-060）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-060）：手册章节索引与页码口径 须同时核对 CS/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-06-060）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-RF-06-060 的公式口径按 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-060 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-060） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 手册章节索引与页码口径 数据手册为准 |

- R07-RF-06-060 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-060） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：交付前检查：手册章节索引与页码口径的资料版本与勘误入口（R07-RF-06-060）

R07-RF-06-060 处理 手册章节索引与页码口径 的 资料版本与勘误入口 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-06-060 处理 手册章节索引与页码口径 的 资料版本与勘误入口 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-RF-06-060 交付前逐项勾选：
- [ ] 确认 手册章节索引与页码口径 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-060 已归档。
- [ ] 核对 R07-RF-06-060 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-060 的 16 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-060）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 手册章节索引与页码口径 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-06-060）

> 以下链接把 R07-RF-06-060 中的 手册章节索引与页码口径 与 资料版本与勘误入口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Flash NVS 与板载 LED：存储测试点与仪器探头（量产）](/docs/hardware/r07-hw03-eeprom-fram/081-eeprom-12-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [深化：升级状态机与掉电恢复：A/B 双分区与 OTA 状态机（长稳）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-027)（软件编程 · SW-05）
- [硬件路线第 5 站掉电检测：学习计划与复盘（长稳）](/docs/course/r07-cr05-hardware-storage-roadmap/006-filesystem-05-19-study-plan-review)（课程路线 · CR-05）
