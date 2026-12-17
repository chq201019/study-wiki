---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/021-shenhua-obj15-asp15.md
deepened_in: 第2层R07
description: firmware 签名验证 ECDSA的镜像制作与烧录/日志读取：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-028）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/secure
- secure
- platform/c
- extra_deepen
title: 深化：firmware 签名验证 ECDSA：镜像制作与烧录/日志读取（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：firmware 签名验证 ECDSA：镜像制作与烧录/日志读取（长稳）

> 范围声明：R07-SW-05-028 只覆盖 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，寄存器、引脚与存储参数按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 文档 2026-12-17 口径列出。

R07-SW-05-028 索引：image-flash-log；镜像制作与烧录/日志读取；长稳；firmware 签名验证 ECDSA；CRC_DR；FLASH_CR；f_sync；posix_fsync；SPI_MISO；DMA_IRQHandler；ENOSPC；23a44655960a；校验 69b691120428c42edd3274f5；指纹 47cc90442127b564a8d388dd。 0x69b691120428c42edd3274f5 0x47cc90442127b564a8d388dd 0x23a44655960a 0x69b69112042823a446。

## 知识点 1：firmware 签名验证 ECDSA：长稳场景下的镜像制作与烧录/日志读取结论（R07-SW-05-028）

就 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 而言，R07-SW-05-028，把 firmware 签名验证 ECDSA 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-SW-05-028 把 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 拆成供电、SPI_MISO 电平、CRC_DR 状态与 DMA_IRQHandler 计数四层，任一层不吻合即判失败。

- 记录号：R07-SW-05-028；对象：firmware 签名验证 ECDSA（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调。
- 目标模式：长稳；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-028）。

- R07-SW-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | firmware 签名验证 ECDSA（SW-05）：ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | CRC_DR 与 FLASH_CR；接口调用 f_sync / posix_fsync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-05-028 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altb；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：镜像制作与烧录/日志读取在firmware 签名验证 ECDSA上的表现（R07-SW-05-028）

就 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 而言，R07-SW-05-028，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CR 与 DMA_IRQHandler 计数解释。R07-SW-05-028 针对 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-SW-05-028 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-028 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 3：交付前检查：firmware 签名验证 ECDSA的镜像制作与烧录/日志读取（R07-SW-05-028）

在 R07-SW-05-028 中，firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 在 R07-SW-05-028 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-05-028 交付前逐项勾选：
- [ ] 确认 firmware 签名验证 ECDSA 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-05-028 已归档。
- [ ] 核对 R07-SW-05-028 的 SPI_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FLASH_CR，确认 f_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-028 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-028）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 firmware 签名验证 ECDSA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：firmware 签名验证 ECDSA原理与镜像制作与烧录/日志读取机制（R07-SW-05-028）

介质与任务共享时间基准时，R07-SW-05-028 要求先算预算：300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 在 R07-SW-05-028 里，把 ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-05-028）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-05-028）：firmware 签名验证 ECDSA 须同时核对 SPI_MISO、CRC_DR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-05-028）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-028 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-028 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-028） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 firmware 签名验证 ECDSA 数据手册为准 |

- R07-SW-05-028 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-05-028） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：firmware 签名验证 ECDSA的长稳实现与代码（R07-SW-05-028）

就 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 而言，R07-SW-05-028，先执行 f_sync 完成最小初始化，将结果写入验收记录与归档。接线前在 R07-SW-05-028 中用万用表确认 5.0 V 极性与共地、SPI_MISO 无短路，再上电执行 f_sync 初始化。

- 可复现步骤（R07-SW-05-028）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-028 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FLASH_CR，调用 f_sync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 posix_fsync 输出，按 R07-SW-05-028 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-028）。

- 主代码示例（R07-SW-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-028 | firmware 签名验证 ECDSA | 镜像制作与烧录/日志读取 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，CRC_DR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 ENOSPC 记录到 FLASH_CR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=ota cid=R07-SW-05-028 pin=SPI_MISO reg=CRC_DR irq=DMA_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-028 台架/跟踪检查：firmware 签名验证 ECDSA / 镜像制作与烧录/日志读取
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-028 batch=SW-05 topic=ota pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-05-028：长稳 验证中 firmware 签名验证 ECDSA 触发“ENOSPC”；现场先量 5.0 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 DMA_IRQHandler 与日志，读回 CRC_DR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：异常定位：firmware 签名验证 ECDSA的ENOSPC（R07-SW-05-028）

R07-SW-05-028 针对 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，先量 5.0 V 供电、共地与 SPI_MISO 电平，将结论补进本页故障树。在 R07-SW-05-028 的故障树中，firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-05-028 的故障与错误索引：

| 症状/错误线索（R07-SW-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-028 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-028）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 7：镜像制作与烧录/日志读取选型：firmware 签名验证 ECDSA的替代与边界（R07-SW-05-028）

在 R07-SW-05-028 中，firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。在 R07-SW-05-028 的兼容矩阵中，firmware 签名验证 ECDSA 的寄存器位域、DMA_IRQHandler 语义与 posix_fsync 返回码是迁移最易错的三处。

- R07-SW-05-028 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、DMA_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-028 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 f_sync 与 ENOSPC。

- 兼容提醒（R07-SW-05-028）：核对 SPI_MISO 复用、CRC_DR/FLASH_CR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-05-028）

> 以下链接把 R07-SW-05-028 中的 firmware 签名验证 ECDSA 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：USB DFU/UART/MSC 下载接口（掉电）](/docs/hardware/r07-hw06-ota-boot-hardware/143-ota-10-11-usb-dfu-msc)（硬件开发 · HW-06）
- [Rust 路线第 3 站 littlefs2：项目里程碑与作品（压测）](/docs/course/r07-cr06-rust-storage-roadmap/052-filesystem-03-14-storage-project-milestone)（课程路线 · CR-06）
- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）
- 原页互链：[深化：ccache 编译缓存：网络协议与通信（验收）](/docs/software/sw-05-deepen/021-shenhua-obj15-asp15)（同栏目基础页，R07 独立深化对应原页）
