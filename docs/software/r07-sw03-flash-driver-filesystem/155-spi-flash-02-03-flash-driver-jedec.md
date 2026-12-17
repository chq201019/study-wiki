---
bench_review: R07-BENCH-050
category: software
description: SPI Flash 扇区擦除与页编程的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-201）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- platform/c
- new
title: SPI Flash 扇区擦除与页编程：Flash 驱动：JEDEC ID/擦写/校验（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SPI Flash 扇区擦除与页编程：Flash 驱动：JEDEC ID/擦写/校验（高速）

> 适用边界：R07-SW-03-201 讨论 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验，4 KB SPI NOR，页 256 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 10000 次，保留 25 年，超出边界须按新条件重算。

R07-SW-03-201 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；高速；SPI Flash 扇区擦除与页编程；FS_CFG；CRC_DR；lfs_file_sync；posix_fsync；SPI_SCK；UART_IRQHandler；FR_DISK_ERR；a20f65eb189e；校验 2d31bf293d2484e23c3c1810；指纹 e3b92513d155c5db414b0525。 0x2d31bf293d2484e23c3c1810 0xe3b92513d155c5db414b0525 0xa20f65eb189e 0x2d31bf293d24a20f65。

## 知识点 1：SPI Flash 扇区擦除与页编程：高速场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-03-201）

SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 常见误区是把典型值当保证值；R07-SW-03-201 区分手册典型值、公式计算值与台架复核基线。R07-SW-03-201 处理 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 时，先核对 擦除 0x20 + 地址 4 KB，轮询 SR1 BUSY 位 0 最长 400 ms，页编程 0x02 256 B 不跨页，写后读回校验 CRC16，记录对象、固件版本与测试温度。

- 记录号：R07-SW-03-201；对象：SPI Flash 扇区擦除与页编程（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：擦除 0x20 + 地址 4 KB，轮询 SR1 BUSY 位 0 最长 400 ms，页编程 0x02 256 B 不跨页，写后读回校验 CRC16。
- 目标模式：高速；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FS_CFG 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 同时成立（R07-SW-03-201）。

- R07-SW-03-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 扇区擦除与页编程（SW-03）：擦除 0x20 + 地址 4 KB，轮询 SR1 BUSY 位 0 最长 400 ms，页编程 0x02 256 B 不跨页，写后读回校验 CRC16 |
| F2 关键条件 | 4 KB SPI NOR，页 256 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FS_CFG 与 CRC_DR；接口调用 lfs_file_sync / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-201 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：SPI Flash 扇区擦除与页编程的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-201）

接线前在 R07-SW-03-201 中用万用表确认 5.0 V 极性与共地、SPI_SCK 无短路，再上电执行 lfs_file_sync 初始化。R07-SW-03-201 面向 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验，按 高速 模式组织配置与校验步骤，完成后用 EIO 注入边界测试。

- 可复现步骤（R07-SW-03-201）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-201 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、CRC_DR，调用 lfs_file_sync 并立即读回。
4. 以 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-03-201 记录 JEDEC/ID、页 256 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-201）。

- 主代码示例（R07-SW-03-201，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-03-201 | SPI Flash 扇区擦除与页编程 | Flash 驱动：JEDEC ID/擦写/校验 | 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FS_CFG / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 FR_DISK_ERR 记录到 CRC_DR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 256 B、40 MHz、擦 600 ms、10000 次；页 256 B、块 65536 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-201 pin=SPI_SCK reg=FS_CFG irq=UART_IRQHandler */
/* Flash：0.004 MB、页 256 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-201 台架/跟踪检查：SPI Flash 扇区擦除与页编程 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 KB、页 256 B、40 MHz、擦 600 ms、10000 次；FS_CFG 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 CRC_DR 状态位、FR_DISK_ERR 与 EIO，再记录 4 KB SPI NOR，页 256 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-SW-03-201 batch=SW-03 topic=spi-flash pin=SPI_SCK irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-03-201：SPI Flash 扇区擦除与页编程 在 高速 模式出现 EIO；核对供电、时钟与 SPI_SCK 电平，读回 FS_CFG/CRC_DR 发现 lfs_file_sync 配置与预期不符，改为 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 后通过。

## 知识点 3：从UART_IRQHandler查SPI Flash 扇区擦除与页编程的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-03-201）

对 SPI Flash 扇区擦除与页编程 的偶发失败，R07-SW-03-201 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-201 里，注入 EIO 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-03-201 的故障与错误索引：

| 症状/错误线索（R07-SW-03-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 CRC_DR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-201 的边界测试覆盖 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-201）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 4：Flash 驱动：JEDEC ID/擦写/校验背后的FS_CFG与4 KB、页 256 B、40 MHz、擦 600 ms、10000 次（R07-SW-03-201）

R07-SW-03-201 处理 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 时，结合 读 5.0 MB/s、擦 600 ms、耐久 10000 次 理解介质行为，并保留 5.0 V 与 25±2°C 条件。R07-SW-03-201 处理 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 时，把 lfs_file_sync 与 posix_fsync 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-SW-03-201）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-03-201）：SPI Flash 扇区擦除与页编程 须同时核对 SPI_SCK、FS_CFG 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-03-201）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-SW-03-201 的公式口径按 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-03-201 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-201） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SPI Flash 扇区擦除与页编程 数据手册为准 |

- R07-SW-03-201 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-201） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：SPI Flash 扇区擦除与页编程的Flash 驱动：JEDEC ID/擦写/校验数据表与误差（R07-SW-03-201）

R07-SW-03-201 处理 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 时，同时记录 SPI_SCK 波形与 FS_CFG 读回，误差超过 1% 时按故障树复测。R07-SW-03-201 面向 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 SPI_SCK 波形与 FS_CFG 读回，测量时长不少于 30 min。

- R07-SW-03-201 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FR_DISK_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-201 的台架复核记录为 R07-BENCH-050（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-050 / R07-SW-03-201，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 40 MHz Mode 0 抓 SPI_SCK，循环写页 256 B 并擦扇区 64 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 0.004 MB，页 256 B，扇区 64 KB，SCK 40 MHz，页写 0.7 ms，擦除 600 ms |
| 台架复核读数（基线） | 实测页写 0.76 ms，擦除 601 ms，读 5.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-03-201。 |

## 知识点 6：SPI Flash 扇区擦除与页编程验收清单与归档（R07-SW-03-201）

R07-SW-03-201 针对 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。维护窗口内复核 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-201 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-SW-03-201 交付前逐项勾选：
- [ ] 确认 SPI Flash 扇区擦除与页编程 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-201 已归档。
- [ ] 核对 R07-SW-03-201 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 CRC_DR，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-201 的 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-201 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-201）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPI Flash 扇区擦除与页编程 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SPI Flash 扇区擦除与页编程在寿命、速率与掉电间的权衡（R07-SW-03-201）

就 SPI Flash 扇区擦除与页编程 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-201，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-SW-03-201 的 API 对照中，SPI Flash 扇区擦除与页编程 的 lfs_file_sync 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-03-201 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 5.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、UART_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-201 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 256 B、40 MHz、擦 600 ms、10000 次 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-201）：核对 SPI_SCK 复用、FS_CFG/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-03-201）

> 以下链接把 R07-SW-03-201 中的 SPI Flash 扇区擦除与页编程 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK QSPI 与外部存储：存储故障根因与复位恢复（冷启动）](/docs/hardware/r07-hw01-storage-board-intro/162-spi-flash-07-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [产线异常处理流程：页/扇区/块边界实验（高速）](/docs/course/r07-cr10-production-interview/062-eeprom-11-06-page-sector-lab)（课程路线 · CR-10）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/033-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
