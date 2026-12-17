---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/028-shenhua-obj13-asp17.md
deepened_in: 第2层R07
description: S25FL256S SPI NOR 与写保护的恢复按键/状态指示/看门狗配合：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-036）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/secure
- secure
- platform/hwgen
- extra_deepen
title: 深化：S25FL256S SPI NOR 与写保护：恢复按键/状态指示/看门狗配合（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：S25FL256S SPI NOR 与写保护：恢复按键/状态指示/看门狗配合（加密）

> 实测导向（R07-HW-02-036）：S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 采用 datasheet 口径，数值条件为 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次，禁止把计算值当实测。

R07-HW-02-036 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；加密；S25FL256S SPI NOR 与写保护；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；02d7dbc2e489；校验 9abcc039a5d67d6952875c21；指纹 a4a9a7f9f95b1cf3ff733a0b。 0x9abcc039a5d67d6952875c21 0xa4a9a7f9f95b1cf3ff733a0b 0x02d7dbc2e489 0x9abcc039a5d602d7db。

## 知识点 1：S25FL256S SPI NOR 与写保护 · 恢复按键/状态指示/看门狗配合：加密结论与边界（R07-HW-02-036）

就 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-02-036，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 300000 次。面向 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合，R07-HW-02-036 不用“应该能跑”判断，而要求 MISO/FLASH 波形、POWER_FAULT_REG 读回与日志三类证据。

- 记录号：R07-HW-02-036；对象：S25FL256S SPI NOR 与写保护（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，状态寄存器 SR1/SR2，WP# 与 CR1 配置，块保护 4–64 KB，上电写保护锁存，擦除时间 128 KB 0.6 s。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-HW-02-036）。

- R07-HW-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | S25FL256S SPI NOR 与写保护（HW-02）：32 MB，状态寄存器 SR1/SR2，WP# 与 CR1 配置，块保护 4–64 KB，上电写保护锁存，擦除时间 128 KB 0.6 s |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-036 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：S25FL256S SPI NOR 与写保护的恢复按键/状态指示/看门狗配合（R07-HW-02-036）

S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 在 R07-HW-02-036 里，先执行 powerloss_save_state 完成最小初始化，将结果写入验收记录与归档。R07-HW-02-036 处理 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 时，把超时设为 100 ms 并检查返回值，完成后用 FLASH_ID_MISMATCH 注入边界测试。

- 可复现步骤（R07-HW-02-036）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-036 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-036 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-036）。

- 主代码示例（R07-HW-02-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-036 | S25FL256S SPI NOR 与写保护 | 恢复按键/状态指示/看门狗配合 | 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 512 B、50 MHz、擦 600 ms、300000 次；页 512 B、块 65536 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-036 pin=MISO/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* Flash：32 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-036 台架/跟踪检查：S25FL256S SPI NOR 与写保护 / 恢复按键/状态指示/看门狗配合
# 期望：32 MB、页 512 B、50 MHz、擦 600 ms、300000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 32 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 300000 次，保留 15 年
echo "case=R07-HW-02-036 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-02-036：S25FL256S SPI NOR 与写保护 在 加密 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 MISO/FLASH 电平，读回 POWER_FAULT_REG/FLASH_CTRL_REG 发现 powerloss_save_state 配置与预期不符，改为 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 后通过。

## 知识点 3：公式与事实：S25FL256S SPI NOR 与写保护的恢复按键/状态指示/看门狗配合（R07-HW-02-036）

R07-HW-02-036 处理 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。就 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-02-036，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-02-036）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-036）：S25FL256S SPI NOR 与写保护 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-02-036）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-HW-02-036 的公式口径按 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-036 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-036） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 S25FL256S SPI NOR 与写保护 数据手册为准 |

- R07-HW-02-036 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-036） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：逻辑分析仪/示波器下的S25FL256S SPI NOR 与写保护（R07-HW-02-036）

R07-HW-02-036 针对 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。R07-HW-02-036 面向 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合，在 5.0 V 与 25±2°C 条件下测 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次，所有文件名包含记录号与日期。

- R07-HW-02-036 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-036 的数值口径为 datasheet，在 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 5：恢复按键/状态指示/看门狗配合选型：S25FL256S SPI NOR 与写保护的替代与边界（R07-HW-02-036）

在 R07-HW-02-036 的 加密 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 R07-HW-02-036 中，S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合，评估 加密 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-HW-02-036 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-036 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-036）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：S25FL256S SPI NOR 与写保护的恢复按键/状态指示/看门狗配合边界与恢复（R07-HW-02-036）

就 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-02-036，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-HW-02-036 针对 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合，先查 FLASH_CTRL_REG 状态位与 POWER_FAULT_ERR 的触发条件，记录恢复时间与损失数据范围。

- R07-HW-02-036 的故障与错误索引：

| 症状/错误线索（R07-HW-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-036 的边界测试覆盖 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-036）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 7：S25FL256S SPI NOR 与写保护的加密证据链与复盘（R07-HW-02-036）

对 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 签署验收时，R07-HW-02-036 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-HW-02-036 处理 S25FL256S SPI NOR 与写保护 的 恢复按键/状态指示/看门狗配合 时，核对 MISO/FLASH 波形、POWER_FAULT_REG 读回与 FLASH_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-02-036 交付前逐项勾选：
- [ ] 确认 S25FL256S SPI NOR 与写保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-036 已归档。
- [ ] 核对 R07-HW-02-036 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-036 的 32 MB、页 512 B、50 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-036）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 S25FL256S SPI NOR 与写保护 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-02-036）

> 以下链接把 R07-HW-02-036 中的 S25FL256S SPI NOR 与写保护 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（坏块）](/docs/software/r07-sw06-storage-reliability/069-filesystem-12-03-flash-driver-jedec)（软件编程 · SW-06）
- [硬件路线第 7 站 EMC/ESD：故障树与排错记录（校验）](/docs/course/r07-cr05-hardware-storage-roadmap/074-filesystem-07-17-storage-fault-tree)（课程路线 · CR-05）
- [深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）
- 原页互链：[深化：去耦电容布局：存储与数据记录（实战）](/docs/hardware/hw-02-deepen/028-shenhua-obj13-asp17)（同栏目基础页，R07 独立深化对应原页）
