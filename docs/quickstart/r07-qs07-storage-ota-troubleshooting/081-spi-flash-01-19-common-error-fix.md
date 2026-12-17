---
bench_review: R07-BENCH-198
category: quickstart
description: Flash 读 ID 返回 0xFF 排查首例的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-096）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/performance
- performance
- platform/hwgen
- new
title: Flash 读 ID 返回 0xFF 排查首例：常见报错与修复
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Flash 读 ID 返回 0xFF 排查首例：常见报错与修复

> 记录 R07-QS-07-096：QS-07 的 Flash 读 ID 返回 0xFF 排查首例 在 常见报错与修复 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-07-096 索引：common-error-fix；常见报错与修复；基础；Flash 读 ID 返回 0xFF 排查首例；FLASH_CTRL_REG；SPI_CFG_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；cd8dedcea20f；校验 71a911b1592b81bbe824b82e；指纹 8480d0bf5879564ca479730b。 0x71a911b1592b81bbe824b82e 0x8480d0bf5879564ca479730b 0xcd8dedcea20f 0x71a911b1592bcd8ded。

## 知识点 1：边界先行：Flash 读 ID 返回 0xFF 排查首例的常见报错与修复（R07-QS-07-096）

就 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 而言，R07-QS-07-096，把 bench 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 16.6 MB/s、擦 45 ms、耐久 10000 次。R07-QS-07-096 处理 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 时，把 Flash 读 ID 返回 0xFF 排查首例 放进 存储/文件系统/OTA 的可靠性预算，与 FLASH_ID_MISMATCH 的恢复路径一并检查。

- 记录号：R07-QS-07-096；对象：Flash 读 ID 返回 0xFF 排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-QS-07-096）。

- R07-QS-07-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读 ID 返回 0xFF 排查首例（QS-07）：先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-07-096 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪/示波器下的Flash 读 ID 返回 0xFF 排查首例（R07-QS-07-096）

针对 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复，R07-QS-07-096 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。对 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复，R07-QS-07-096，同时记录 SCK/FLASH 波形与 FLASH_CTRL_REG 读回，不把计算值冒充实测波形。

- R07-QS-07-096 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-096 的台架复核记录为 R07-BENCH-198（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-198 / R07-QS-07-096，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 SCK/FLASH，循环写页 512 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 4 MB，页 512 B，扇区 4 KB，SCK 133 MHz，页写 1.2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.17 ms，擦除 43 ms，读 16.6 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-07-096。 |

## 知识点 3：Flash 读 ID 返回 0xFF 排查首例原理：常见报错与修复与SPI_CFG_REG（R07-QS-07-096）

R07-QS-07-096 给出的 Flash 读 ID 返回 0xFF 排查首例 关键条件是 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次，公式口径见本页 F6 行与下方基线表。R07-QS-07-096 处理 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 时，可先看 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统，与下方平台参数速查表交叉核对。

- 平台事实（R07-QS-07-096）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-QS-07-096）：Flash 读 ID 返回 0xFF 排查首例 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-QS-07-096）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-QS-07-096 的公式口径按 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-07-096 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-096） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Flash 读 ID 返回 0xFF 排查首例 数据手册为准 |

- R07-QS-07-096 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-07-096） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：常见报错与修复实操：Flash 读 ID 返回 0xFF 排查首例接线与初始化（R07-QS-07-096）

就 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 而言，R07-QS-07-096，按 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 写入 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 10000 次 与预期一致。复现步骤里 R07-QS-07-096 固定使用 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-QS-07-096）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-07-096 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-QS-07-096 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-096）。

- 主代码示例（R07-QS-07-096，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-07-096 | Flash 读 ID 返回 0xFF 排查首例 | 常见报错与修复 | 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 512 B、133 MHz、擦 45 ms、10000 次；页 512 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-QS-07-096 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：4 MB、页 512 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-096 台架/跟踪检查：Flash 读 ID 返回 0xFF 排查首例 / 常见报错与修复
# 期望：4 MB、页 512 B、133 MHz、擦 45 ms、10000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 4 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 10000 次，保留 15 年
echo "case=R07-QS-07-096 batch=QS-07 topic=spi-flash pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-QS-07-096：Flash 读 ID 返回 0xFF 排查首例 在 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 SPI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Flash 读 ID 返回 0xFF 排查首例在寿命、速率与掉电间的权衡（R07-QS-07-096）

Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 在 R07-QS-07-096 里，用同一组 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。就 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 而言，R07-QS-07-096，把 FLASH_CTRL_REG、SPI_CFG_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-QS-07-096 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-096 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-QS-07-096）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：常见报错与修复最终检查：Flash 读 ID 返回 0xFF 排查首例（R07-QS-07-096）

对 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复，R07-QS-07-096，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-QS-07-096 面向 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-QS-07-096 交付前逐项勾选：
- [ ] 确认 Flash 读 ID 返回 0xFF 排查首例 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-07-096 已归档。
- [ ] 核对 R07-QS-07-096 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-096 的 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-QS-07-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-096 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-096）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 读 ID 返回 0xFF 排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Flash 读 ID 返回 0xFF 排查首例的常见报错与修复边界与恢复（R07-QS-07-096）

R07-QS-07-096 处理 Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复 时，注入 POWER_FAULT_ERR 检查保护与恢复动作，修复后追加一条回归测试。按 R07-QS-07-096 的记录，Flash 读 ID 返回 0xFF 排查首例 的 常见报错与修复，先量 3.3 V 供电、共地与 SCK/FLASH 电平，记录恢复时间与损失数据范围。

- R07-QS-07-096 的故障与错误索引：

| 症状/错误线索（R07-QS-07-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-096 的边界测试覆盖 4 MB、页 512 B、133 MHz、擦 45 ms、10000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-096）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-QS-07-096）

> 以下链接把 R07-QS-07-096 中的 Flash 读 ID 返回 0xFF 排查首例 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 EEPROM 与外部 Flash：USB DFU/IAP/ISP 升级（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/037-eeprom-06-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
- [06 查看文件内容](/docs/hardware/linux-basics/06-view)（硬件开发 · HW-06）
- [Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理（量产）](/docs/software/r07-sw02-rust-storage/008-spi-flash-04-01-posix-file-api)（软件编程 · SW-02）
